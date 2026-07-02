from pydantic import BaseModel, Field
from typing import Literal

from llm import get_main_llm
from templates import COMPLAINT_TEMPLATES


class Complaint(BaseModel):
    severity: Literal["LOW", "MEDIUM", "HIGH"] = Field(
        description=(
            "Assess the urgency of the complaint. "
            "Use 'HIGH' for immediate financial/legal threats, "
            "'MEDIUM' for standard operational delays, "
            "and 'LOW' for general feedback or minor issues."
        )
    )

    category: str = Field(
        description=(
            "Categorize the complaint into a core business area. "
            "Examples: Billing, Claims Processing, Customer Service, Technical Support."
        )
    )

    summary: str = Field(
        description=(
            "One-sentence summary of the customer's issue without any personal data."
        )
    )


# Structured LLM for complaint analysis
llm = get_main_llm().with_structured_output(Complaint)


def analyze_complaint(text):
    """
    Extract structured information from a customer complaint.
    Returns: Complaint object with severity, category, and summary.
    """
    return llm.invoke(text)


def create_response(complaint, analysis):
    severity = analysis.severity.upper()
    category = analysis.category
    summary = analysis.summary

    # Select template based on severity level
    template = COMPLAINT_TEMPLATES[severity]

    prompt = f"""
You are an insurance customer service assistant.

Use this approved company template:

{template}

IMPORTANT CONTEXT:
Category: {category}
Summary: {summary}

Customer message:
{complaint}

Rules:
- Keep the structure of the template
- Personalize slightly using context
- Be polite and empathetic
- Do not admit legal responsibility
- Do not invent policies
"""

    response = get_main_llm().invoke(prompt)

    return {
        "severity": severity,
        "category": category,
        "summary": summary,
        "answer": response.content
    }