from fastapi import APIRouter, HTTPException

from models.request_models import AgentRequest
from models.response_models import AgentResponse

from agent.planner import planner
from utils.logger import logger
from agent.executor import executor
from tools.document_tool import document_tool
import time

router = APIRouter(
    prefix="",
    tags=["Agent"],
)


@router.get("/health", tags=["Health"])
async def health_check():
    logger.info("Health check requested.")

    return {
        "status": "healthy"
    }


@router.post(
    "/agent",
    response_model=AgentResponse,
    summary="Submit a request to the autonomous AI agent",
)
async def run_agent(request: AgentRequest) -> AgentResponse:
    """
    Temporary endpoint to verify OpenAI integration.
    """

    logger.info("Received request.")

    if len(request.request.strip()) < 15:
        raise HTTPException(
            status_code=400,
            detail="Please provide a more descriptive request.",
        )

    try:
        start = time.perf_counter()

        plan = planner.create_plan(request.request)

        execution_results = executor.execute_plan(
            user_request=request.request,
            plan=plan,
        )

        document_path = document_tool.generate_document(
            title=request.request,
            user_request=request.request,
            execution_results=execution_results,
        )
        total_execution_time = round(
            time.perf_counter() - start,
            2,
        )

        metadata = {
            "total_tasks": len(plan.tasks),
            "completed_tasks": sum(
                1
                for result in execution_results
                if result.status == "completed"
            ),
            "failed_tasks": sum(
                1
                for result in execution_results
                if result.status == "failed"
            ),
            "execution_time_seconds": total_execution_time,
        }

        logger.info("Execution plan created successfully.")

        return AgentResponse(
            status="success",
            message="Execution plan generated successfully.",
            plan=plan,
            execution_results=execution_results,
            document_path=document_path,
            metadata=metadata,
        )

    except Exception:

        logger.exception("Failed to process request.")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate AI response.",
        )