
import pytest
from pydantic import ValidationError

from app.services.planning.schemas import (
    ResearchInterpretation,
    ResearchObjective,
    ResearchMethodology,
    EvidenceStrategy,
    ResearchBoundaries,
    ResearchPlan,
)


def build_valid_plan():
    return ResearchPlan(
        interpretation=ResearchInterpretation(
            original_question=(
                "How does reflux ratio affect energy consumption "
                "and separation efficiency in distillation columns?"
            ),
            interpretation=(
                "Investigate the relationship between reflux ratio, "
                "energy demand and separation performance."
            ),
            domain="engineering",
            problem_type="process performance investigation",
        ),
        objectives=[
            ResearchObjective(
                description=(
                    "Investigate how reflux ratio influences energy consumption."
                ),
                priority="primary",
            ),
        ],
        methodology=ResearchMethodology(
            approach="Literature-based engineering investigation",
            rationale=(
                "Compare reported relationships between reflux ratio and performance."
            ),
        ),
        evidence_strategy=EvidenceStrategy(
            evidence_requirements=[
                "Quantitative energy consumption measurements"
            ],
            potential_source_types=[
                "Journal articles",
                "Technical reports",
            ],
            search_directions=[
                "Distillation energy optimisation"
            ],
        ),
        boundaries=ResearchBoundaries(
            assumptions=[
                "A conventional distillation column is being considered."
            ]
        ),
    )


def test_valid_research_plan():
    plan = build_valid_plan()

    assert plan.interpretation.domain == "engineering"
    assert len(plan.objectives) == 1


def test_research_plan_requires_an_objective():
    data = build_valid_plan().model_dump()
    data["objectives"] = []

    with pytest.raises(ValidationError):
        ResearchPlan(**data)


def test_research_objective_rejects_invalid_priority():
    with pytest.raises(ValidationError):
        ResearchObjective(
            description="Investigate the influence of reflux ratio.",
            priority="urgent",
        )


def test_research_plan_serializes_to_dictionary():
    plan = build_valid_plan()
    result = plan.model_dump()

    assert isinstance(result, dict)
    assert result["interpretation"]["domain"] == "engineering"
    assert isinstance(result["evidence_strategy"], dict)
