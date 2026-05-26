import dotenv

# Load environment variables first
dotenv.load_dotenv()

import json
import argparse
from pathlib import Path

from src.database.session import get_engine, get_session, Base
from src.database.models import CttMaster, DomainRetail, DomainPorts, StoryTemplate

def filter_kwargs(model_class, record):
    """Filters a dictionary to only include keys that match the model's columns."""
    valid_keys = {c.name for c in model_class.__table__.columns}
    return {k: v for k, v in record.items() if k in valid_keys}

def main():
    parser = argparse.ArgumentParser(description="Seed Gold Layer Database.")
    parser.add_argument("--dry-run", action="store_true", help="Perform a dry run without modifying the database.")
    args = parser.parse_args()

    engine = get_engine()

    if not args.dry_run:
        # Reset database idempotently
        print("Dropping all tables...")
        Base.metadata.drop_all(engine)
        print("Creating all tables...")
        Base.metadata.create_all(engine)
    else:
        print("--- DRY RUN: Skipping table drop and creation ---")

    data_dir = Path("data/silver")

    def load_json(filename):
        filepath = data_dir / filename
        if not filepath.exists():
            print(f"Warning: {filepath} not found.")
            return []
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    # Load data
    print("Loading data from Silver JSON files...")
    ctt_data = load_json("silver_ctts.json")
    retail_data = load_json("silver_retail_numbers.json")
    ports_data = load_json("silver_ports_entities.json")
    stories_data = load_json("silver_econ_stories.json")

    # Mapping to SQLAlchemy models
    ctt_models = [CttMaster(**filter_kwargs(CttMaster, r)) for r in ctt_data]
    retail_models = [DomainRetail(**filter_kwargs(DomainRetail, r)) for r in retail_data]
    ports_models = [DomainPorts(**filter_kwargs(DomainPorts, r)) for r in ports_data]
    stories_models = [StoryTemplate(**filter_kwargs(StoryTemplate, r)) for r in stories_data]

    if not args.dry_run:
        # Insert into database in a single transaction
        print("Inserting data into Gold layer database...")
        with get_session() as session:
            if ctt_models:
                session.add_all(ctt_models)
            if retail_models:
                session.add_all(retail_models)
            if ports_models:
                session.add_all(ports_models)
            if stories_models:
                session.add_all(stories_models)
        print("--- Database successfully seeded ---")
    else:
        print("--- DRY RUN: Skipping database insertion ---")

    print(f"{'Would insert' if args.dry_run else 'Inserted'} {len(ctt_models)} rows into CttMaster table.")
    print(f"{'Would insert' if args.dry_run else 'Inserted'} {len(retail_models)} rows into DomainRetail table.")
    print(f"{'Would insert' if args.dry_run else 'Inserted'} {len(ports_models)} rows into DomainPorts table.")
    print(f"{'Would insert' if args.dry_run else 'Inserted'} {len(stories_models)} rows into StoryTemplate table.")

if __name__ == "__main__":
    main()
