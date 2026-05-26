"""
Test configuration and fixtures

Shared pytest fixtures and configuration for all tests.
"""

import pytest
from pathlib import Path


@pytest.fixture
def test_data_dir():
    """Return path to test data directory."""
    return Path(__file__).parent / "test_data"


@pytest.fixture
def sample_question():
    """Return a sample benchmark question for testing."""
    return {
        "question_id": "QMCO-001",
        "question_text": "A shipment of 25 tonnes must be moved from Gdansk, Poland (PLGDN) to Barcelona, Spain (ESBCN).",
        "cognitive_template": "QMCO",
        "grounding_facts": [
            {"fact_id": "KB-0123", "text": "Rail Transport Cost: €1500 base + €0.85/km"},
        ],
        "ground_truth_answer": "The most cost-effective option is Rail Transport with a total cost of €3582.50.",
        "ground_truth_reasoning": "1. Query Maps API for route distance\n2. Calculate: €1500 + (2450km × €0.85/km) = €3582.50"
    }


@pytest.fixture
def sample_knowledge_base():
    """Return sample knowledge base entries."""
    return [
        {
            "fact_id": "KB-0001",
            "category": "transportation_costs",
            "text": "Rail transport base cost: €1500 + €0.85/km",
            "source": "CPIM Part 2, Chapter 5"
        },
        {
            "fact_id": "KB-0002",
            "category": "location_data",
            "text": "Barcelona (ESBCN): 41.3851°N, 2.1734°E",
            "source": "UN/LOCODE"
        }
    ]


# TODO: Add more fixtures as needed
