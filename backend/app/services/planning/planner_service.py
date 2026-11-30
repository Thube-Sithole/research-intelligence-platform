
from app.services.planning.schemas import (
    EvidenceStrategy,
    ResearchBoundaries,
    ResearchInterpretation,
    ResearchMethodology,
    ResearchObjective,
    ResearchPlan,
    ResearchVariable,
)


def classify_problem_type(question: str) -> str:
    """Apply transparent baseline rules to classify a research question."""

    normalized = question.lower()

    if any(term in normalized for term in ["relationship", "correlation", "association"]):
        return "relationship investigation"

    if any(term in normalized for term in ["effect", "impact", "influence", "affect"]):
        return "impact or performance investigation"

    if any(term in normalized for term in ["compare", "comparison", "versus"]):
        return "comparative investigation"

    if any(term in normalized for term in ["predict", "prediction", "forecast"]):
        return "predictive investigation"

    return "exploratory investigation"


def build_objectives(problem_type: str) -> list[ResearchObjective]:
    """Generate initial objectives based on the classified problem."""

    objective_templates = {
        "relationship investigation": [
            (
                "Identify the key factors involved in the relationship.",
                "primary",
            ),
            (
                "Examine the evidence describing the nature and strength "
                "of the relationship.",
                "secondary",
            ),
        ],
        "impact or performance investigation": [
            (
                "Identify the factors influencing the outcome under investigation.",
                "primary",
            ),
            (
                "Evaluate how changes in the identified factors relate "
                "to the reported outcomes.",
                "secondary",
            ),
        ],
        "comparative investigation": [
            (
                "Identify the alternatives or conditions being compared.",
                "primary",
            ),
            (
                "Evaluate similarities, differences and relevant performance "
                "indicators.",
                "secondary",
            ),
        ],
        "predictive investigation": [
            (
                "Identify the factors and evidence relevant to the prediction task.",
                "primary",
            ),
            (
                "Examine the approaches and performance measures used "
                "for prediction.",
                "secondary",
            ),
        ],
        "exploratory investigation": [
            (
                "Identify the principal concepts and dimensions "
                "of the research problem.",
                "primary",
            ),
            (
                "Explore the available evidence and identify "
                "important knowledge gaps.",
                "secondary",
            ),
        ],
    }

    return [
        ResearchObjective(
            description=description,
            priority=priority,
        )
        for description, priority in objective_templates[problem_type]
    ]


def identify_variables(question: str, domain: str) -> list[ResearchVariable]:
    """Identify variables using explicit, limited baseline rules."""

    normalized = question.lower()

    if (
        domain.lower() == "engineering"
        and "reflux ratio" in normalized
        and "distillation" in normalized
    ):
        return [
            ResearchVariable(
                name="Reflux ratio",
                role="independent",
                description=(
                    "The ratio of liquid returned to the column "
                    "relative to distillate withdrawn."
                ),
            ),
            ResearchVariable(
                name="Energy consumption",
                role="dependent",
                description=(
                    "The energy demand associated with operating "
                    "the distillation process."
                ),
            ),
            ResearchVariable(
                name="Separation efficiency",
                role="dependent",
                description=(
                    "A measure of the effectiveness of component separation."
                ),
            ),
        ]

    return []


def build_methodology(problem_type: str) -> ResearchMethodology:
    """Propose a preliminary methodology."""

    approaches = {
        "relationship investigation": (
            "Structured evidence review",
            "Examine available studies and evaluate the reported "
            "relationships between relevant variables.",
        ),
        "impact or performance investigation": (
            "Comparative evidence review",
            "Evaluate reported outcomes under different conditions "
            "and identify supporting experimental or observational evidence.",
        ),
        "comparative investigation": (
            "Comparative research approach",
            "Compare the identified alternatives using relevant "
            "criteria and available evidence.",
        ),
        "predictive investigation": (
            "Predictive modelling evidence review",
            "Examine available predictive methods, datasets "
            "and reported performance measures.",
        ),
        "exploratory investigation": (
            "Structured exploratory evidence review",
            "Explore relevant literature and identify established "
            "concepts, evidence and knowledge gaps.",
        ),
    }

    approach, rationale = approaches[problem_type]

    return ResearchMethodology(
        approach=approach,
        rationale=rationale,
        alternatives=[
            "Primary experimental investigation, where appropriate",
            "Simulation or computational analysis, where appropriate",
        ],
    )


def build_evidence_strategy(domain: str) -> EvidenceStrategy:
    """Define initial evidence requirements for the selected domain."""

    source_types = {
        "engineering": [
            "Peer-reviewed engineering journals",
            "Conference proceedings",
            "Technical reports",
            "Experimental and simulation studies",
        ],
        "medical": [
            "Peer-reviewed clinical research",
            "Systematic reviews",
            "Clinical guidelines",
            "Observational and experimental studies",
        ],
        "science": [
            "Peer-reviewed scientific journals",
            "Experimental studies",
            "Research datasets",
        ],
        "ai": [
            "Peer-reviewed AI research",
            "Conference proceedings",
            "Technical papers",
            "Benchmark datasets",
        ],
        "business": [
            "Peer-reviewed business research",
            "Industry reports",
            "Economic datasets",
            "Organisational case studies",
        ],
    }

    return EvidenceStrategy(
        evidence_requirements=[
            "Evidence directly relevant to the research question",
            "Clearly documented research methods",
            "Reported findings and associated limitations",
        ],
        potential_source_types=source_types.get(
            domain.lower(),
            [
                "Peer-reviewed research",
                "Academic books",
                "Technical reports",
            ],
        ),
        search_directions=[
            f"Research literature relating to {domain}",
            "Relevant theories, concepts and established terminology",
            "Recent developments and unresolved research questions",
        ],
    )


def build_research_plan(question: str, domain: str) -> ResearchPlan:
    """Generate a validated preliminary research plan."""

    problem_type = classify_problem_type(question)

    interpretation = ResearchInterpretation(
        original_question=question,
        interpretation=(
            f"Investigate the research problem described by the question "
            f"within the {domain} domain."
        ),
        domain=domain,
        problem_type=problem_type,
    )

    return ResearchPlan(
        interpretation=interpretation,
        objectives=build_objectives(problem_type),
        methodology=build_methodology(problem_type),
        variables=identify_variables(question, domain),
        evidence_strategy=build_evidence_strategy(domain),
        boundaries=ResearchBoundaries(
            assumptions=[
                "The supplied research question represents the intended "
                "investigation.",
                "The proposed methodology has not yet been independently "
                "validated.",
            ],
            unresolved_questions=[
                "Are there specific geographic, temporal or system boundaries?",
                "Are there preferred evidence sources or publication date limits?",
            ],
        ),
    )
