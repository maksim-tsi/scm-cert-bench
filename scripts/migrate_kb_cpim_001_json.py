#!/usr/bin/env python3
"""
KB-CPIM-001 JSON Migration Script

Purpose: Standardize KB-CPIM-001 JSON files to match the benchmark format used in 
KB-CPIM-002 and KB-CPIM-003.

Changes:
1. Convert "questions" array → "mcqs" array
2. Standardize question structure:
   - "question_id" → "id" (format: "mcq-001", "mcq-002", etc.)
   - "question_text" → "question"
   - "rationale" → "explanation"
   - "ctt_type" → "ctt"
3. Extract questions from multi-category files (section-d, section-g)
4. Create backup of original files
5. Generate migration report

Author: Maksim Ilin
Date: November 7, 2025
"""

import json
import os
import shutil
from datetime import datetime
from typing import Dict, List, Any, Optional

class KBCPIM001Migrator:
    """Migrates KB-CPIM-001 JSON files to standard benchmark format."""
    
    def __init__(self, kb_dir: str):
        self.kb_dir = kb_dir
        self.backup_dir = os.path.join(kb_dir, "backup_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
        self.migration_report = []
        self.total_migrated = 0
        
    def create_backup(self, filepath: str) -> str:
        """Create backup of original file."""
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)
        
        filename = os.path.basename(filepath)
        backup_path = os.path.join(self.backup_dir, filename)
        shutil.copy2(filepath, backup_path)
        return backup_path
    
    def standardize_question(self, question: Dict[str, Any], index: int) -> Dict[str, Any]:
        """Convert old question format to new MCQ format."""
        mcq = {}
        
        # ID: Convert "C-QOPT-001" → "mcq-001"
        mcq["id"] = f"mcq-{str(index + 1).zfill(3)}"
        
        # Question text
        mcq["question"] = question.get("question_text", question.get("question", ""))
        
        # Options: Standardize format
        options = question.get("options", [])
        if isinstance(options, dict):
            # Format: {"A": "text", "B": "text", ...}
            mcq["options"] = [f"{key}) {value}" for key, value in sorted(options.items())]
        elif options and isinstance(options, list) and len(options) > 0 and isinstance(options[0], dict):
            # Format: [{"letter": "A", "text": "..."}, ...]
            mcq["options"] = [f"{opt.get('letter', '')}) {opt.get('text', '')}" for opt in options]
        elif options and isinstance(options, list):
            # Format: ["A) text", "B) text", ...] or just ["text1", "text2", ...]
            mcq["options"] = options
        else:
            mcq["options"] = []
        
        # Correct answer
        mcq["correct_answer"] = question.get("correct_answer", "")
        
        # Explanation: Use rationale or explanation
        mcq["explanation"] = question.get("rationale", question.get("explanation", ""))
        
        # CTT: Standardize field name
        mcq["ctt"] = question.get("ctt_type", question.get("ctt", ""))
        
        # Difficulty
        mcq["difficulty"] = question.get("difficulty", "intermediate")
        
        # Optional fields: preserve if present
        optional_fields = [
            "key_concept", "common_errors", "grid_data", "apics_terminology",
            "learning_objectives", "topic_area", "source_citation", "routing_data",
            "load_calculation_detail", "scenario_context", "diagnostic_analysis",
            "ctt_mapping", "difficulty_rationale"
        ]
        
        for field in optional_fields:
            if field in question:
                mcq[field] = question[field]
        
        return mcq
    
    def migrate_simple_format(self, filepath: str) -> Optional[Dict[str, Any]]:
        """Migrate files with 'questions' array to 'mcqs' array format."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        if "questions" not in data:
            return None
        
        # Create backup
        backup_path = self.create_backup(filepath)
        
        # Convert questions to mcqs
        questions = data.pop("questions")
        mcqs = [self.standardize_question(q, i) for i, q in enumerate(questions)]
        data["mcqs"] = mcqs
        
        # Update metadata
        if "metadata" in data:
            data["metadata"]["mcqs_generated"] = len(mcqs)
            data["metadata"]["migration_date"] = datetime.now().strftime("%Y-%m-%d")
            data["metadata"]["migration_note"] = "Migrated from 'questions' to 'mcqs' array format"
        
        # Save migrated file
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        self.migration_report.append({
            "file": os.path.basename(filepath),
            "status": "SUCCESS",
            "questions_migrated": len(mcqs),
            "backup": backup_path
        })
        
        self.total_migrated += len(mcqs)
        return data
    
    def migrate_multi_category_format(self, filepath: str) -> Optional[Dict[str, Any]]:
        """Migrate files with multiple question categories (section-d, section-g)."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Create backup
        backup_path = self.create_backup(filepath)
        
        # Extract all questions from different categories
        all_questions = []
        
        # Check for various question category keys
        question_keys = [
            "conceptual_questions",
            "quantitative_questions", 
            "differentiation_questions",
            "strategic_questions",
            "optimization_questions"
        ]
        
        for key in question_keys:
            if key in data:
                questions = data.pop(key)
                if isinstance(questions, list):
                    all_questions.extend(questions)
                elif isinstance(questions, dict) and "questions" in questions:
                    all_questions.extend(questions["questions"])
        
        if not all_questions:
            self.migration_report.append({
                "file": os.path.basename(filepath),
                "status": "SKIPPED",
                "reason": "No questions found in expected categories"
            })
            return None
        
        # Convert to standard MCQ format
        mcqs = [self.standardize_question(q, i) for i, q in enumerate(all_questions)]
        data["mcqs"] = mcqs
        
        # Update metadata
        if "metadata" in data:
            data["metadata"]["mcqs_generated"] = len(mcqs)
            data["metadata"]["migration_date"] = datetime.now().strftime("%Y-%m-%d")
            data["metadata"]["migration_note"] = "Migrated from multi-category format to 'mcqs' array"
        
        # Save migrated file
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        self.migration_report.append({
            "file": os.path.basename(filepath),
            "status": "SUCCESS",
            "questions_migrated": len(mcqs),
            "backup": backup_path
        })
        
        self.total_migrated += len(mcqs)
        return data
    
    def migrate_all(self):
        """Migrate all KB-CPIM-001 files."""
        files_to_migrate = [
            ("section-c-complete-mcq-set.json", "simple"),
            ("section-c-master-planning-questions.json", "simple"),
            ("section-d-material-requirements-planning-questions.json", "multi_category"),
            ("section-e-capacity-management-questions.json", "simple"),
            ("section-e-complete-mcq-set.json", "simple"),
            ("section-g-inventory-management-questions.json", "multi_category")
        ]
        
        print("=" * 70)
        print("KB-CPIM-001 JSON Migration Script")
        print("=" * 70)
        print()
        
        for filename, format_type in files_to_migrate:
            filepath = os.path.join(self.kb_dir, filename)
            
            if not os.path.exists(filepath):
                print(f"⚠️  SKIPPED: {filename} (file not found)")
                self.migration_report.append({
                    "file": filename,
                    "status": "SKIPPED",
                    "reason": "File not found"
                })
                continue
            
            print(f"🔄 Migrating: {filename}")
            
            try:
                result = None
                if format_type == "simple":
                    result = self.migrate_simple_format(filepath)
                elif format_type == "multi_category":
                    result = self.migrate_multi_category_format(filepath)
                
                if result:
                    mcq_count = len(result.get("mcqs", []))
                    print(f"   ✅ SUCCESS: {mcq_count} questions migrated")
                else:
                    print(f"   ⚠️  SKIPPED: No questions found")
            except Exception as e:
                import traceback
                error_msg = f"{type(e).__name__}: {str(e)}"
                print(f"   ❌ ERROR: {error_msg}")
                print(f"   Traceback: {traceback.format_exc()}")
                self.migration_report.append({
                    "file": filename,
                    "status": "ERROR",
                    "error": error_msg
                })
            
            print()
        
        self.generate_migration_report()
    
    def generate_migration_report(self):
        """Generate comprehensive migration report."""
        print("=" * 70)
        print("MIGRATION REPORT")
        print("=" * 70)
        print()
        
        success_count = sum(1 for r in self.migration_report if r["status"] == "SUCCESS")
        error_count = sum(1 for r in self.migration_report if r["status"] == "ERROR")
        skipped_count = sum(1 for r in self.migration_report if r["status"] == "SKIPPED")
        
        print(f"📊 Summary:")
        print(f"   Total files processed: {len(self.migration_report)}")
        print(f"   ✅ Successful: {success_count}")
        print(f"   ❌ Errors: {error_count}")
        print(f"   ⚠️  Skipped: {skipped_count}")
        print(f"   📝 Total questions migrated: {self.total_migrated}")
        print()
        
        print("📁 Backup Location:")
        print(f"   {self.backup_dir}")
        print()
        
        # Save report to JSON
        report_path = os.path.join(self.kb_dir, "MIGRATION-REPORT.json")
        with open(report_path, 'w') as f:
            json.dump({
                "migration_date": datetime.now().isoformat(),
                "total_questions_migrated": self.total_migrated,
                "files_processed": self.migration_report,
                "backup_directory": self.backup_dir
            }, f, indent=2)
        
        print(f"📄 Full report saved to: {report_path}")
        print()
        
        # Save report to Markdown
        report_md_path = os.path.join(self.kb_dir, "MIGRATION-REPORT.md")
        with open(report_md_path, 'w') as f:
            f.write("# KB-CPIM-001 JSON Migration Report\n\n")
            f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Total Questions Migrated:** {self.total_migrated}\n\n")
            f.write("## Migration Summary\n\n")
            f.write(f"- ✅ Successful: {success_count}\n")
            f.write(f"- ❌ Errors: {error_count}\n")
            f.write(f"- ⚠️ Skipped: {skipped_count}\n\n")
            f.write("## File Details\n\n")
            
            for report in self.migration_report:
                f.write(f"### {report['file']}\n\n")
                f.write(f"- **Status:** {report['status']}\n")
                if report['status'] == 'SUCCESS':
                    f.write(f"- **Questions Migrated:** {report['questions_migrated']}\n")
                    f.write(f"- **Backup:** `{os.path.basename(report['backup'])}`\n")
                elif report['status'] == 'ERROR':
                    f.write(f"- **Error:** {report.get('error', 'Unknown error')}\n")
                elif report['status'] == 'SKIPPED':
                    f.write(f"- **Reason:** {report.get('reason', 'Unknown reason')}\n")
                f.write("\n")
            
            f.write(f"## Backup Location\n\n")
            f.write(f"`{self.backup_dir}`\n\n")
            f.write("## Migration Notes\n\n")
            f.write("- All original files backed up before migration\n")
            f.write("- Question IDs standardized to `mcq-001`, `mcq-002`, etc.\n")
            f.write("- Field names standardized: `question_text` → `question`, `rationale` → `explanation`, `ctt_type` → `ctt`\n")
            f.write("- Multi-category files flattened to single `mcqs` array\n")
            f.write("- Metadata updated with migration information\n")
        
        print(f"📄 Markdown report saved to: {report_md_path}")
        print()
        print("✅ Migration complete!")


def main():
    """Main execution function."""
    kb_dir = "data/knowledge_base/cpim/raw_outputs/notebooklm/KB-CPIM-001"
    
    if not os.path.exists(kb_dir):
        print(f"❌ Error: Directory not found: {kb_dir}")
        return
    
    migrator = KBCPIM001Migrator(kb_dir)
    migrator.migrate_all()


if __name__ == "__main__":
    main()
