"""
Planner module.

Responsible for generating an execution plan.
"""

from models.response_models import ExecutionPlan

from prompts.planner_prompt import PLANNER_SYSTEM_PROMPT

from services.openai_service import openai_service

from utils.logger import logger


class Planner:
    """
    Autonomous planning component.
    """

    def create_plan(
        self,
        user_request: str,
    ) -> ExecutionPlan:
        """
        Generate an execution plan from a natural language request.
        """

        logger.info("Creating execution plan.")

        plan = openai_service.generate_structured(
            system_prompt=PLANNER_SYSTEM_PROMPT,
            user_prompt=user_request,
            response_model=ExecutionPlan,
        )

        logger.info(
            "Execution plan created with %d tasks.",
            len(plan.tasks),
        )

        # Log every generated task
        for task in plan.tasks:
            logger.info(
                "Task %d | %s | %s",
                task.id,
                task.title,
                task.reason,
            )

        return plan


planner = Planner()