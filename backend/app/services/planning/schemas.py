
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class PlanningModel(BaseModel):
    """Shared validation rules for research planning models."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class ResearchInterpretation(PlanningModel):
    """Describes how the research question has been interpreted."""

    original_question: str = Field(min_length=12, max_length=4000)
    interpretation: str = Field(min_length=10, max_length=2000)
    domain: str = Field(min_length=2, max_length=80)
    problem_type: str = Field(min_length=2, max_length=120)


class ResearchObjective(PlanningModel):
    """An individual objective within a research investigation."""

    description: str = Field(min_length=10, max_length=1000)
    priority: Literal["primary", "secondary"] = "secondary"


class ResearchVariable(PlanningModel):
    """A variable or concept relevant to the investigation."""

    name: str = Field(min_length=2, max_length=200)
    role: Literal[
        "independent",
        "dependent",
        "control",
        "confounding",
        "contextual",
        "not_applicable",
    ]
    description: str = Field(min_length=5, max_length=1000)


class ResearchMethodology(PlanningModel):
    """Proposed methodology and its justification."""

    approach: str = Field(min_length=5, max_length=500)
    rationale: str = Field(min_length=10, max_length=2000)
    alternatives: list[str] = Field(default_factory=list)


class EvidenceStrategy(PlanningModel):
    """Defines the evidence needed to investigate the question."""

    evidence_requirements: list[str] = Field(default_factory=list)
    potential_source_types: list[str] = Field(default_factory=list)
    search_directions: list[str] = Field(default_factory=list)


class ResearchBoundaries(PlanningModel):
    """Defines the proposed boundaries of the investigation."""

    inclusion_criteria: list[str] = Field(default_factory=list)
    exclusion_criteria: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)
    unresolved_questions: list[str] = Field(default_factory=list)


class ResearchPlan(PlanningModel):
    """Complete structured plan for a research investigation."""

    interpretation: ResearchInterpretation
    objectives: list[ResearchObjective] = Field(min_length=1)
    methodology: ResearchMethodology
    variables: list[ResearchVariable] = Field(default_factory=list)
    evidence_strategy: EvidenceStrategy
    boundaries: ResearchBoundaries
