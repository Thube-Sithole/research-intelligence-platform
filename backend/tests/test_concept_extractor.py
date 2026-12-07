
from app.services.planning.planner_service import build_research_plan
from app.services.search.concept_extractor import (
    extract_concepts,
    normalize_concept,
)


def test_extracts_engineering_variables():
    plan = build_research_plan(
        question=(
            "How does reflux ratio affect energy consumption "
            "and separation efficiency in distillation columns?"
        ),
        domain="engineering",
    )

    concepts = extract_concepts(plan)

    names = [concept.concept for concept in concepts]

    assert "Reflux ratio" in names
    assert "Energy consumption" in names
    assert "Separation efficiency" in names


def test_extracts_objectives_and_evidence_requirements():
    plan = build_research_plan(
        question="How does automation affect manufacturing productivity?",
        domain="engineering",
    )

    concepts = extract_concepts(plan)

    assert len(concepts) > 0


def test_concept_names_are_unique():
    plan = build_research_plan(
        question=(
            "How does reflux ratio affect energy consumption "
            "and separation efficiency in distillation columns?"
        ),
        domain="engineering",
    )

    concepts = extract_concepts(plan)
    normalized_names = [
        normalize_concept(concept.concept)
        for concept in concepts
    ]

    assert len(normalized_names) == len(set(normalized_names))


def test_normalize_concept():
    assert normalize_concept("  Energy   Consumption  ") == (
        "energy consumption"
    )
