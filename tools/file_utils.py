"""
File utility functions.

Provides helper methods for working with file names and paths.
"""

import re
from datetime import datetime


def sanitize_filename(text: str, max_words: int = 5) -> str:
    """
    Generate a safe filename from user input.

    Args:
        text: Original user request.
        max_words: Maximum number of words to include.

    Returns:
        A filesystem-safe filename.
    """

    # Convert to lowercase
    text = text.lower()

    # Keep only letters, numbers and spaces
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Split into words
    words = text.split()

    # Limit filename length
    filename = "_".join(words[:max_words])

    # Fallback if nothing remains
    if not filename:
        filename = "document"

    return filename


def generate_document_filename(user_request: str) -> str:
    """
    Generate a timestamped document filename.

    Example:
        ai_hospital_management_proposal_20260704_181530.docx
    """

    safe_name = sanitize_filename(user_request)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    return f"{safe_name}_{timestamp}.docx"