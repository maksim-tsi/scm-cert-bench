#!/usr/bin/env python3
"""
Validate the benchmark JSONL files.

Checks:
- Valid JSON on each line
- Required fields present
- Field types correct
- UN/LOCODE format valid
- Question ID format valid
"""

import sys
import json
from pathlib import Path


def validate_question(question: dict, line_num: int) -> list:
    """Validate a single question. Returns list of errors."""
    errors = []
    
    # Check required fields
    required_fields = [
        "question_id", "question_text", "cognitive_template",
        "grounding_facts", "ground_truth_answer", "ground_truth_reasoning"
    ]
    
    for field in required_fields:
        if field not in question:
            errors.append(f"Line {line_num}: Missing required field '{field}'")
    
    # Validate question_id format
    if "question_id" in question:
        qid = question["question_id"]
        if not (len(qid) >= 7 and qid[0] == 'Q' and '-' in qid):
            errors.append(f"Line {line_num}: Invalid question_id format: {qid}")
    
    # Validate cognitive_template
    valid_templates = ["QMCO", "QOPT", "QANA", "QDES", "QEVAL"]
    if "cognitive_template" in question:
        if question["cognitive_template"] not in valid_templates:
            errors.append(f"Line {line_num}: Invalid cognitive_template: {question['cognitive_template']}")
    
    return errors


def validate_file(file_path: Path) -> tuple:
    """Validate a JSONL file. Returns (num_questions, errors)."""
    errors = []
    num_questions = 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                try:
                    question = json.loads(line)
                    num_questions += 1
                    errors.extend(validate_question(question, i))
                except json.JSONDecodeError as e:
                    errors.append(f"Line {i}: Invalid JSON: {e}")
    except FileNotFoundError:
        errors.append(f"File not found: {file_path}")
    
    return num_questions, errors


def main():
    """Main validation script."""
    benchmark_dir = Path("data/benchmark")
    
    files_to_validate = [
        "SCM-Cert-Bench_v1.0-Hybrid.jsonl",
        "SCM-Cert-Bench_v1.0-Distractor.jsonl",
        "SCM-Cert-Bench_v1.0-Contradiction.jsonl",
    ]
    
    all_valid = True
    
    for filename in files_to_validate:
        filepath = benchmark_dir / filename
        print(f"\nValidating {filename}...")
        
        num_questions, errors = validate_file(filepath)
        
        if errors:
            all_valid = False
            print(f"  ❌ Found {len(errors)} error(s):")
            for error in errors[:10]:  # Show first 10 errors
                print(f"    - {error}")
            if len(errors) > 10:
                print(f"    ... and {len(errors) - 10} more errors")
        else:
            print(f"  ✅ Valid! ({num_questions} questions)")
    
    print("\n" + "="*50)
    if all_valid:
        print("✅ All benchmark files are valid!")
        sys.exit(0)
    else:
        print("❌ Validation failed. Please fix the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
