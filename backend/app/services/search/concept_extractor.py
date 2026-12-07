
import re

from app.services.search.schemas import SearchConcept, SearchTerm
from app.services.planning.schemas import ResearchPlan


def normalize_concept(value: str) -> str:
    """Normalize text for duplicate detection."""
    return re.sub(r"\s+", " ", value.strip().lower())


def extract_concepts(plan: ResearchPlan) -> list[SearchConcept]:
    """
    Extract candidate search concepts from a structured research plan.

    This is a deterministic baseline. It does not claim to discover
    scientifically verified synonyms.
    """

    concepts: list[SearchConcept] = []
    seen: set[str] = set()

    def add_concept(
        name: str,
        description: str,
        relationship: str = "primary",
        required: bool = True,
    ) -> None:
        normalized = normalize_concept(name)

        if not normalized or normalized in seen:
            return

        seen.add(normalized)

        concepts.append(
            SearchConcept(
                concept=name.strip(),
                description=description,
                required=required,
                terms=[
                    SearchTerm(
                        term=name.strip(),
                        relationship=relationship,
                        rationale="Extracted from the structured research plan.",
                        verified=False,
                    )
                ],
            )
        )

    # 1. Extract concepts from research variables.
    for variable in plan.variables:
        add_concept(
            name=variable.name,
            description=variable.description,
            relationship="primary",
        )

    # 2. Extract concepts from research objectives.
    for objective in plan.objectives:
        words = objective.description.split()

        if len(words) >= 3:
            concept_name = " ".join(words[:5])

            add_concept(
                name=concept_name,
                description=objective.description,
                relationship="related",
                required=objective.priority == "primary",
            )

    # 3. Extract concepts from evidence requirements.
    for requirement in plan.evidence_strategy.evidence_requirements:
        add_concept(
            name=requirement,
            description=f"Evidence requirement: {requirement}",
            relationship="related",
            required=False,
        )

    # 4. Use the original research question as a fallback.
    if not concepts:
        add_concept(
            name=plan.interpretation.original_question,
            description="Original research question used as a fallback concept.",
        )

    return concepts
