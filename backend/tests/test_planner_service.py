
from app.services.planning.planner_service import (
    build_research_plan,
    classify_problem_type,
)


ENGINEERING_QUESTION = (
    "How does reflux ratio affect energy consumption "
    "and separation efficiency in distillation columns?"
)


def test_classifies_impact_question():
    result = classify_problem_type(ENGINEERING_QUESTION)

    assert result == "impact or performance investigation"


def test_builds_structured_engineering_plan():
    plan = build_research_plan(
        question=ENGINEERING_QUESTION,
        domain="engineering",
    )

    assert plan.interpretation.domain == "engineering"
    assert len(plan.objectives) >= 1
    assert plan.methodology.approach
    assert len(plan.variables) == 3


def test_identifies_engineering_variables():
    plan = build_research_plan(
        question=ENGINEERING_QUESTION,
        domain="engineering",
    )

    variable_roles = {
        variable.name: variable.role
        for variable in plan.variables
    }

    assert variable_roles["Reflux ratio"] == "independent"
    assert variable_roles["Energy consumption"] == "dependent"
    assert variable_roles["Separation efficiency"] == "dependent"


def test_supports_other_domains():
    plan = build_research_plan(
        question="How does artificial intelligence affect business productivity?",
        domain="business",
    )

    assert plan.interpretation.domain == "business"
    assert "Industry reports" in plan.evidence_strategy.potential_source_types
    assert len(plan.variables) == 0


def test_preserves_original_research_question():
    plan = build_research_plan(
        question=ENGINEERING_QUESTION,
        domain="engineering",
    )

    assert plan.interpretation.original_question == ENGINEERING_QUESTION
