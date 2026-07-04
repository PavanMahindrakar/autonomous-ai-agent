"""
Document generation tool.

Responsible for creating Microsoft Word documents.
"""

from datetime import datetime
from pathlib import Path

from docx import Document
from docx.shared import Pt

from models.response_models import ExecutionResult
from tools.file_utils import generate_document_filename
from utils.logger import logger


class DocumentTool:
    """
    Generates Word documents from execution results.
    """

    def __init__(self) -> None:

        self.output_dir = Path("generated_docs")
        self.output_dir.mkdir(exist_ok=True)

    def generate_document(
        self,
        title: str,
        user_request: str,
        execution_results: list[ExecutionResult],
    ) -> str:
        """
        Generate a DOCX document.
        """

        logger.info("Generating Word document.")

        document = Document()

        title_heading = document.add_heading(title, level=1)
        title_heading.style.font.size = Pt(18)

        generated_at = datetime.now().strftime("%d-%m-%Y %H:%M")

        document.add_paragraph(
            f"Generated on: {generated_at}"
        )

        document.add_paragraph(
            "=" * 70
        )

        document.add_paragraph()

        sections_written = 0

        for result in execution_results:

            if not result.include_in_document:
                continue

            heading = (
                result.task_title
                .replace("Draft ", "")
                .replace("Generate ", "")
                .replace("Create ", "")
                .strip()
            )

            document.add_heading(
                heading,
                level=2,
            )

            document.add_paragraph(
                result.output
            )

            document.add_paragraph()

            sections_written += 1

        filename = generate_document_filename(user_request)

        file_path = self.output_dir / filename

        document.save(file_path)

        logger.info(
            "Document generated successfully."
        )

        logger.info(
            "Sections written: %d",
            sections_written,
        )

        logger.info(
            "Saved document: %s",
            file_path,
        )

        return str(file_path)


document_tool = DocumentTool()