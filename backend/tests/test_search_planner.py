
from app.services.planning.planner_service import build_research_plan
from app.services.search.search_planner import build_search_plan


def test_builds_complete_search_plan():
    research_plan = build_research_plan(
        question=(
            "How does reflux ratio affect energy consumption "
            "and separation efficiency in distillation columns?"
        ),
        domain="engineering",
    )

    search_plan = build_search_plan(research_plan)

    assert len(search_plan.concepts) > 0
    assert search_plan.boolean_query
    assert search_plan.status == "awaiting_review"
    assert search_plan.human_review_required is True


def test_search_plan_contains_limitations():
    research_plan = build_research_plan(
        question="How does automation affect manufacturing productivity?",
        domain="engineering",
    )

    search_plan = build_search_plan(research_plan)

    assert len(search_plan.limitations) > 0


def test_search_terms_are_unverified_by_default():
    research_plan = build_research_plan(
        question=(
            "How does reflux ratio affect energy consumption "
            "and separation efficiency in distillation columns?"
        ),
        domain="engineering",
    )

    search_plan = build_search_plan(research_plan)

    for concept in search_plan.concepts:
        for term in concept.terms:
            assert term.verified is False
