
from typing import Literal

from pydantic import Field

from app.services.planning.schemas import PlanningModel


class SearchTerm(PlanningModel):
    """A candidate term associated with a research concept."""

    term: str = Field(min_length=2, max_length=200)

    relationship: Literal[
        "primary",
        "synonym",
        "broader",
        "narrower",
        "related",
        "controlled_vocabulary",
    ]

    rationale: str = Field(min_length=5, max_length=500)

    # False until independently verified.
    verified: bool = False


class SearchConcept(PlanningModel):
    """A concept group used to construct literature searches."""

    concept: str = Field(min_length=2, max_length=200)

    description: str = Field(min_length=5, max_length=1000)

    required: bool = True

    terms: list[SearchTerm] = Field(min_length=1)


class DatabaseQuery(PlanningModel):
    """A search expression prepared for a particular database."""

    database: str = Field(min_length=2, max_length=100)

    query: str = Field(min_length=3, max_length=4000)

    syntax_notes: str = Field(default="", max_length=1000)


class SearchConstraints(PlanningModel):
    """Proposed search boundaries and filters."""

    date_range: str | None = None

    languages: list[str] = Field(default_factory=list)

    publication_types: list[str] = Field(default_factory=list)

    inclusion_guidance: list[str] = Field(default_factory=list)

    exclusion_guidance: list[str] = Field(default_factory=list)


class SearchPlan(PlanningModel):
    """Complete, reviewable literature search strategy."""

    strategy_summary: str = Field(min_length=10, max_length=2000)

    concepts: list[SearchConcept] = Field(min_length=1)

    boolean_query: str = Field(min_length=3, max_length=4000)

    database_queries: list[DatabaseQuery] = Field(
        default_factory=list
    )

    constraints: SearchConstraints = Field(
        default_factory=SearchConstraints
    )

    limitations: list[str] = Field(default_factory=list)

    status: Literal[
        "draft",
        "awaiting_review",
        "approved",
    ] = "draft"

    human_review_required: bool = True
