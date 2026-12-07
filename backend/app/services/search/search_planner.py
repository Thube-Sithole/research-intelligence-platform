from app.services.planning.schemas import ResearchPlan

from app.services.search.concept_extractor import extract_concepts
from app.services.search.query_builder import build_boolean_query
from app.services.search.schemas import SearchPlan


def build_search_plan(
    research_plan: ResearchPlan,
) -> SearchPlan:
    """
    Generate a structured search plan from an approved-format
    research plan.

    This service creates a draft search strategy. It does not
    execute searches or claim that candidate terms are verified.
    """

    concepts = extract_concepts(research_plan)

    boolean_query = build_boolean_query(concepts)

    return SearchPlan(
        strategy_summary=(
            "A preliminary Boolean search strategy generated "
            "from the structured research plan. Candidate terms "
            "require human review before execution."
        ),
        concepts=concepts,
        boolean_query=boolean_query,
        limitations=[
            "Concept extraction currently uses deterministic rules.",
            "Candidate synonyms have not been independently verified.",
            "Database-specific query syntax has not yet been implemented.",
            "No literature databases have been queried.",
        ],
        status="awaiting_review",
        human_review_required=True,
    )
