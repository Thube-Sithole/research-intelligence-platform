
from app.graph.state import ResearchState
from app.services.planning.planner_service import build_research_plan


def plan_research(state: ResearchState) -> ResearchState:
    """Generate a structured research plan and update workflow state."""

    plan = build_research_plan(
        question=state["question"],
        domain=state.get("domain", "general"),
    )

    return {
        "research_plan": plan.model_dump(mode="json"),
        "status": "plan_ready_for_review",
        "workflow_events": [
            {
                "event": "plan_created",
                "actor": "system",
                "run_id": state.get("run_id"),
                "status": "plan_ready_for_review",
            }
        ],
    }
