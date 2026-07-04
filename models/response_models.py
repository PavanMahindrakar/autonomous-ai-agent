"""
Response models used across the Autonomous AI Agent.
"""

from typing import Any

from pydantic import BaseModel, Field


class Task(BaseModel):
    """
    Represents a single task in the execution plan.
    """
    id: int
    title: str
    reason: str
    include_in_document: bool = True


class ExecutionPlan(BaseModel):
    """
    Planner output.
    """

    tasks: list[Task] = Field(default_factory=list)


class ExecutionResult(BaseModel):
    task_id: int
    task_title: str
    include_in_document: bool
    status: str = "completed"
    output: str
    execution_time: float | None = None


class AgentResponse(BaseModel):
    """
    Final API response.
    """

    status: str

    message: str

    plan: ExecutionPlan | None = None

    execution_results: list[ExecutionResult] = Field(default_factory=list)

    document_path: str | None = None

    metadata: dict[str, Any] = Field(default_factory=dict)