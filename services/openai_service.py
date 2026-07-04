"""
OpenAI Service

Responsible for all interactions with the OpenAI Responses API.
"""

from openai import OpenAI
from openai import (
    AuthenticationError,
    APIConnectionError,
    RateLimitError,
    APIError,
)

from config import (
    OPENAI_API_KEY,
    MODEL_NAME,
    MAX_OUTPUT_TOKENS,
)

from utils.logger import logger
import json
from typing import Type

from pydantic import BaseModel, ValidationError


class OpenAIService:
    """
    Wrapper around the OpenAI Responses API.
    """

    def __init__(self) -> None:
        """
        Initialize OpenAI client.
        """

        if not OPENAI_API_KEY:
            logger.error("OPENAI_API_KEY not found.")

            raise ValueError(
                "OPENAI_API_KEY is missing. Please configure your .env file."
            )

        self.client = OpenAI(api_key=OPENAI_API_KEY)

        logger.info("OpenAI client initialized successfully.")

    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        """
        Generate text using the OpenAI Responses API.

        Args:
            system_prompt: System instructions.
            user_prompt: User request.

        Returns:
            Generated response text.

        Raises:
            Exception if generation fails.
        """

        try:
            logger.info("Sending request to OpenAI.")

            response = self.client.responses.create(
                model=MODEL_NAME,
                instructions=system_prompt,
                input=user_prompt,
                max_output_tokens=MAX_OUTPUT_TOKENS,
            )

            logger.info("Response received successfully.")

            return response.output_text

        except AuthenticationError:
            logger.exception("OpenAI Authentication Failed.")
            raise

        except APIConnectionError:
            logger.exception("Unable to connect to OpenAI.")
            raise

        except RateLimitError:
            logger.exception("OpenAI rate limit exceeded.")
            raise

        except APIError:
            logger.exception("OpenAI API Error.")
            raise

        except Exception:
            logger.exception("Unexpected error while generating response.")
            raise

    def generate_structured(
        self,
        system_prompt: str,
        user_prompt: str,
        response_model: Type[BaseModel],
    ) -> BaseModel:
        """
        Generate structured output and validate it using a Pydantic model.
        """

        try:
            logger.info("Generating structured response.")

            response = self.client.responses.create(
                model=MODEL_NAME,
                instructions=system_prompt,
                input=user_prompt,
                max_output_tokens=MAX_OUTPUT_TOKENS,
            )

            text = response.output_text.strip()

            logger.info("Parsing structured response.")

            data = json.loads(text)

            validated = response_model.model_validate(data)

            logger.info("Structured response validated successfully.")

            return validated

        except json.JSONDecodeError:
            logger.exception("Invalid JSON received from OpenAI.")
            raise

        except ValidationError:
            logger.exception("Response validation failed.")
            raise

        except Exception:
            logger.exception("Failed generating structured response.")
            raise


# Singleton instance
openai_service = OpenAIService()