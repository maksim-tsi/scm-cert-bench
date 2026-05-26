import os
import json
import uuid
import argparse
import logging
import sys
from pathlib import Path
from typing import List, Union, Optional
from urllib.parse import urlparse

from dotenv import find_dotenv, load_dotenv
from pydantic import BaseModel, ValidationError
from sqlalchemy.sql.expression import func

# Ensure project packages (src/) can be imported when running as a script.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.database.session import get_session
from src.database.models import CttMaster, StoryTemplate, DomainRetail, DomainPorts

# Initialize Logger
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def _is_valid_http_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
    except Exception:
        return False
    if parsed.scheme not in {"http", "https"}:
        return False
    if not parsed.netloc:
        return False
    return True


def init_phoenix_tracing() -> Optional[object]:
    """
    Initialize Phoenix OTEL tracing for OpenRouter/OpenAI calls.

    Tracing is disabled if:
      - PHOENIX_COLLECTOR_ENDPOINT is missing/unexpanded/invalid, OR
      - tracing dependencies are missing in the active interpreter environment.
    """
    raw_endpoint = os.getenv("PHOENIX_COLLECTOR_ENDPOINT")
    if not raw_endpoint:
        logger.info("Phoenix tracing disabled (missing PHOENIX_COLLECTOR_ENDPOINT).")
        return None

    expanded_endpoint = os.path.expandvars(raw_endpoint).strip()
    if "${" in expanded_endpoint:
        logger.error(
            "Phoenix tracing disabled (PHOENIX_COLLECTOR_ENDPOINT still contains '${...}'): %r",
            expanded_endpoint,
        )
        return None
    if not _is_valid_http_url(expanded_endpoint):
        logger.error(
            "Phoenix tracing disabled (invalid PHOENIX_COLLECTOR_ENDPOINT): %r",
            expanded_endpoint,
        )
        return None

    try:
        from phoenix.otel import register
        from openinference.instrumentation.openai import OpenAIInstrumentor
    except ImportError as e:
        logger.error("Phoenix tracing disabled (missing tracing deps in venv): %s", e)
        return None

    project_name = os.getenv("PHOENIX_PROJECT_NAME", "scm-cert-bench-generator")

    logger.info("Initializing Phoenix tracing (project=%s, endpoint=%s)...", project_name, expanded_endpoint)
    tracer_provider = register(
        project_name=project_name,
        endpoint=expanded_endpoint,
        protocol="http/protobuf",
        batch=True,
    )
    OpenAIInstrumentor().instrument(tracer_provider=tracer_provider)
    logger.info("Phoenix tracing enabled.")
    return tracer_provider

# Output Schema
class SyntheticTask(BaseModel):
    task_id: str
    scenario_context: str
    agent_prompt: str
    required_skills: List[str]
    ground_truth_reasoning: str
    ground_truth_answer: Union[str, float]

def sample_triad(session):
    """Randomly samples the Triad from the Gold Layer Database."""
    ctt = session.query(CttMaster).order_by(func.random()).first()
    story = session.query(StoryTemplate).order_by(func.random()).first()
    
    if not ctt or not story:
        raise ValueError("Missing CTT Master or StoryTemplate data. Ensure database is seeded.")
    
    domain_model = DomainRetail if ctt.domain_tag.lower() == 'retail' else DomainPorts
    numbers = session.query(domain_model).order_by(func.random()).first()
    if not numbers:
        # Fallback if specific domain table is empty
        numbers = session.query(DomainRetail).order_by(func.random()).first()
         
    return ctt, story, numbers

def extract_json_safely(raw_text: str) -> str:
    """Strips <think> tags and attempts to extract JSON body."""
    # Strip <think> reasoning tags
    clean_text = raw_text.split("</think>")[-1] if "</think>" in raw_text else raw_text
    
    # Locate JSON block bounds
    start_idx = clean_text.find('{')
    end_idx = clean_text.rfind('}')
    
    if start_idx != -1 and end_idx != -1:
        return clean_text[start_idx:end_idx+1]
    return clean_text.strip()

def generate_task(ctt, story, numbers, dry_run=False) -> Optional[SyntheticTask]:
    """Generates the task by assembling the Meta-Prompt and calling OpenRouter."""
    
    # Construct numbers JSON mapping depending on the model (Retail vs Ports)
    if isinstance(numbers, DomainRetail):
        numbers_data = {
            "product_category": numbers.product_category,
            "sales_volume": numbers.sales_volume,
            "price": numbers.price,
            "supplier_cost": numbers.supplier_cost,
            "replenishment_lead_time": numbers.replenishment_lead_time,
            "stock_level": numbers.stock_level
        }
    else:
        numbers_data = {
            "entity_name": numbers.entity_name,
            "attributes": numbers.attributes
        }
    
    schema_json = json.dumps(SyntheticTask.model_json_schema(), indent=2)
    
    system_prompt = (
        "You are an expert Supply Chain Data Architect designing PhD-level benchmark tasks for AI agents.\n"
        "Your task is to generate a complex, solvable supply chain problem based on the provided intent, constraints, narrative context, and numerical data.\n"
        "CRITICAL REQUIREMENT: Your final output must be ONLY valid JSON matching the provided schema exactly. "
        "Do NOT include any markdown formatting (like ```json) outside the JSON block. Do not add any conversational text outside the JSON.\n\n"
        f"REQUIRED JSON SCHEMA:\n{schema_json}"
    )
    
    user_prompt = (
        f"SKILL REQUIRED: {ctt.intent}\n"
        f"(Constraints: {ctt.mathematical_constraints})\n"
        f"NARRATIVE CONTEXT: {story.narrative_context}\n"
        f"DATA TO USE: {json.dumps(numbers_data, indent=2)}\n\n"
        "INSTRUCTION: Combine these into a single, highly complex supply chain problem. Do not make the math trivial. "
        "The agent must use the provided data. Output valid JSON matching the required schema. Ensure the ground truth math is accurate."
    )
    
    if dry_run:
        logger.info("\n--- DRY RUN META-PROMPT ---")
        logger.info(f"System Prompt:\n{system_prompt}\n")
        logger.info(f"User Prompt:\n{user_prompt}\n")
        logger.info("---------------------------")
        return None
        
    # Retry Loop for Agentic Self-Healing
    max_retries = 3
    for attempt in range(1, max_retries + 1):
        logger.info(f"Attempt {attempt}/{max_retries} calling OpenRouter...")
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type": "json_object"},
                extra_headers={
                    "HTTP-Referer": os.getenv("OPENROUTER_HTTP_REFERER", "https://github.com/maksim-tsi/scm-cert-bench"),
                    "X-Title": os.getenv("OPENROUTER_X_TITLE", "SCM-Cert-Bench")
                }
            )
            
            raw_output = response.choices[0].message.content
            if not raw_output:
                raise ValueError("Received empty content from LLM.")
                
            clean_json_str = extract_json_safely(raw_output)
            
            # Use Pydantic to parse and validate
            task_obj = SyntheticTask.model_validate_json(clean_json_str)
            logger.info("Successfully generated and validated task.")
            
            return task_obj
            
        except (ValidationError, json.JSONDecodeError) as e:
            logger.error(f"Schema Validation or JSON decoding failed on attempt {attempt}: {e}")
            if attempt == max_retries:
                logger.error("Max retries reached. Task synthesis failed for this iteration.")
                return None
        except Exception as e:
            logger.error(f"Unexpected API error on attempt {attempt}: {e}")
            if attempt == max_retries:
                return None
    return None

def main():
    parser = argparse.ArgumentParser(description="Dev-Bench Task Synthesizer")
    parser.add_argument("--dry-run", action="store_true", help="Print the meta-prompt without calling OpenRouter")
    parser.add_argument("--count", type=int, default=1, help="Number of tasks to generate")
    parser.add_argument(
        "--trace-smoke-test",
        action="store_true",
        help="Initialize Phoenix tracing, emit one dummy span, flush, and exit",
    )
    args = parser.parse_args()

    # Load environment variables deterministically (must happen before any tracing/client setup).
    dotenv_path = find_dotenv(usecwd=True)
    if dotenv_path:
        load_dotenv(dotenv_path, override=True)
        logger.info("Loaded .env from: %s", dotenv_path)
    else:
        load_dotenv(override=True)
        logger.info("No .env discovered via find_dotenv(usecwd=True); attempted default load_dotenv().")

    phoenix_project = os.getenv("PHOENIX_PROJECT_NAME")
    phoenix_raw = os.getenv("PHOENIX_COLLECTOR_ENDPOINT")
    phoenix_expanded = os.path.expandvars(phoenix_raw).strip() if phoenix_raw else None
    logger.info("PHOENIX_PROJECT_NAME=%r", phoenix_project)
    logger.info("PHOENIX_COLLECTOR_ENDPOINT_RAW=%r", phoenix_raw)
    logger.info("PHOENIX_COLLECTOR_ENDPOINT_EXPANDED=%r", phoenix_expanded)

    tracer_provider: Optional[object] = None
    try:
        tracer_provider = init_phoenix_tracing()

        if args.trace_smoke_test:
            if tracer_provider is None:
                logger.error(
                    "Smoke test requires Phoenix tracing, but tracing is disabled. "
                    "Fix PHOENIX_COLLECTOR_ENDPOINT / dependencies and retry."
                )
                raise SystemExit(2)
            try:
                from opentelemetry import trace

                tracer = trace.get_tracer("scm-cert-bench.phoenix.smoke")
                with tracer.start_as_current_span("phoenix_smoke_test"):
                    logger.info("Emitted phoenix_smoke_test span.")
                flushed = tracer_provider.force_flush(timeout_millis=10_000)
                if not flushed:
                    logger.error(
                        "Smoke test failed: tracer_provider.force_flush() returned False "
                        "(spans likely did not reach collector)."
                    )
                    raise SystemExit(2)
                logger.info("Smoke test force_flush: ok.")
            except Exception as e:
                logger.error("Smoke test failed to emit span: %s", e)
                raise
            return

        # Initialize OpenAI client pointing to OpenRouter AFTER tracing is initialized.
        from openai import OpenAI

        openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
        if not openrouter_api_key and not args.dry_run:
            logger.warning("OPENROUTER_API_KEY is missing from environment. API calls will fail.")

        global client
        global MODEL_NAME
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=openrouter_api_key or "dummy-key-for-dry-run",
        )
        MODEL_NAME = os.getenv("OPENROUTER_MODEL", "deepseek/deepseek-r1")

        output_dir = Path("artifacts/generated_tasks")
        if not args.dry_run:
            output_dir.mkdir(parents=True, exist_ok=True)

        output_file = output_dir / "synthetic_tasks.jsonl"

        with get_session() as session:
            for i in range(args.count):
                logger.info("Processing task %d of %d...", i + 1, args.count)

                ctt, story, numbers = sample_triad(session)

                task: Optional[SyntheticTask] = generate_task(ctt, story, numbers, dry_run=args.dry_run)

                if task and not args.dry_run:
                    with open(output_file, "a") as f:
                        f.write(task.model_dump_json() + "\n")
                    logger.info("Task appended to %s", output_file)
    except Exception as e:
        logger.error("Fatal error during execution: %s", e)
        raise
    finally:
        if tracer_provider is not None:
            try:
                tracer_provider.shutdown()
                logger.info("Phoenix flush: ok (tracer_provider.shutdown()).")
            except Exception as e:
                logger.error("Phoenix flush: failed: %s", e)

if __name__ == "__main__":
    main()
