#!/usr/bin/env python3
"""Convert a Mistral uploaded document to markdown via OCR.

Example:
python scripts/mistral_ocr.py \
  --file_id 281b8721-d9bc-4eda-ac95-337d3e8af3ca \
  --file_name manufacturing-planning \
  --output_path data/knowledge_base/cpim/raw_outputs/manufacturing-planning.md
"""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv


def parse_args() -> argparse.Namespace:
    """Parse required command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Run Mistral OCR and save markdown to a target path."
    )
    parser.add_argument(
        "--file_id",
        required=True,
        help="Mistral file ID to process.",
    )
    parser.add_argument(
        "--file_name",
        required=True,
        help="Document name sent to Mistral OCR metadata.",
    )
    parser.add_argument(
        "--output_path",
        required=True,
        help="Path where the converted markdown will be saved.",
    )
    return parser.parse_args()


def extract_markdown(ocr_response: object) -> str:
    """Extract concatenated markdown from OCR response pages."""
    pages = getattr(ocr_response, "pages", None)
    if not pages:
        raise ValueError("OCR response has no pages.")

    chunks = []
    for page in pages:
        markdown = getattr(page, "markdown", "")
        if markdown:
            chunks.append(markdown)

    content = "\n".join(chunks).strip()
    if not content:
        raise ValueError("OCR response did not contain markdown content.")
    return content + "\n"


def main() -> int:
    """Run OCR workflow and save markdown output."""
    args = parse_args()
    load_dotenv()

    try:
        from mistralai.client import Mistral
    except Exception:
        try:
            # Backward compatibility with older mistralai SDK versions.
            from mistralai import Mistral  # type: ignore
        except Exception as exc:
            print(f"ERROR: Failed to import mistralai client: {exc}", file=sys.stderr)
            return 1

    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        print("ERROR: MISTRAL_API_KEY not found. Add it to your .env file.", file=sys.stderr)
        return 1

    output_path = Path(args.output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        client = Mistral(api_key=api_key)

        signed_url = client.files.get_signed_url(file_id=args.file_id)
        ocr_response = client.ocr.process(
            model="mistral-ocr-latest",
            document={
                "type": "document_url",
                "document_url": signed_url.url,
                "document_name": args.file_name,
            },
            include_image_base64=True,
        )

        markdown_content = extract_markdown(ocr_response)
        output_path.write_text(markdown_content, encoding="utf-8")

        print(f"OCR conversion complete: {output_path}")
        return 0

    except Exception as exc:
        print(f"ERROR: OCR conversion failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())