
import pytest

from app.services.search.schemas import SearchConcept, SearchTerm
from app.services.search.query_builder import (
    build_boolean_query,
    format_search_term,
)


def make_concept(name, terms, required=True):
    return SearchConcept(
        concept=name,
        description=f"Research concept: {name}",
        required=required,
        terms=[
            SearchTerm(
                term=term,
                relationship="primary" if i == 0 else "synonym",
                rationale="Test search term.",
            )
            for i, term in enumerate(terms)
        ],
    )


def test_formats_multiword_terms():
    assert format_search_term("energy consumption") == (
        '"energy consumption"'
    )


def test_formats_single_word_terms():
    assert format_search_term("distillation") == "distillation"


def test_builds_or_within_concepts():
    concepts = [
        make_concept(
            "Reflux ratio",
            ["reflux ratio", "reflux rate"],
        )
    ]

    query = build_boolean_query(concepts)

    assert '"reflux ratio"' in query
    assert '"reflux rate"' in query
    assert " OR " in query


def test_builds_and_between_required_concepts():
    concepts = [
        make_concept("Energy", ["energy consumption"]),
        make_concept("Distillation", ["distillation column"]),
    ]

    query = build_boolean_query(concepts)

    assert " AND " in query


def test_ignores_optional_concepts():
    concepts = [
        make_concept("Energy", ["energy consumption"]),
        make_concept(
            "Economics",
            ["economic feasibility"],
            required=False,
        ),
    ]

    query = build_boolean_query(concepts)

    assert "energy consumption" in query
    assert "economic feasibility" not in query


def test_rejects_empty_concepts():
    with pytest.raises(ValueError):
        build_boolean_query([])


def test_rejects_empty_search_term():
    with pytest.raises(ValueError):
        format_search_term("")


def test_rejects_unbalanced_query_input_quotes():
    with pytest.raises(ValueError):
        format_search_term('energy "consumption')
