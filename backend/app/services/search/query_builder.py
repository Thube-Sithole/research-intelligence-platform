
from app.services.search.schemas import SearchConcept


def format_search_term(term: str) -> str:
    """Format a term for a Boolean search expression."""
    cleaned = term.strip()

    if not cleaned:
        raise ValueError("Search terms cannot be empty.")

    if '"' in cleaned:
        raise ValueError(
            "Search terms containing quotation marks "
            "must be normalized before query construction."
        )

    if " " in cleaned:
        return f'"{cleaned}"'

    return cleaned


def build_boolean_query(
    concepts: list[SearchConcept],
) -> str:
    """Build a Boolean query from required concept groups."""

    if not concepts:
        raise ValueError("At least one search concept is required.")

    concept_groups = []

    for concept in concepts:
        if not concept.required:
            continue

        terms = [
            format_search_term(item.term)
            for item in concept.terms
        ]

        unique_terms = list(dict.fromkeys(terms))

        if unique_terms:
            group = " OR ".join(unique_terms)
            concept_groups.append(f"({group})")

    if not concept_groups:
        raise ValueError(
            "At least one required concept with a valid term "
            "is needed to construct a Boolean query."
        )

    return " AND ".join(concept_groups)
