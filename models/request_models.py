"""
Request models for the Autonomous AI Agent.
"""

from pydantic import BaseModel, Field, field_validator


class AgentRequest(BaseModel):
    """
    Request model received from the client.
    """

    request: str = Field(
        ...,
        description="Natural language request for the AI agent.",
        min_length=10,
        examples=[
            "Create a project proposal for an AI chatbot."
        ],
    )

    @field_validator("request")
    @classmethod
    def validate_request(cls, value: str) -> str:
        """
        Validate user request.
        """

        value = value.strip()

        if not value:
            raise ValueError("Request cannot be empty.")

        return value