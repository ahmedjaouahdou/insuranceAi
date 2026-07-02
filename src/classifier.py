from llm import get_small_llm

llm = get_small_llm()


def classify(message):
    # Prompt for the classifier
    prompt = f"""
You are a customer service classifier.
Insurance company context.

Classify the message as exactly one of:

QUESTION:
Customer wants information.

COMPLAINT:
Customer is unhappy, angry, requesting resolution.

Return ONLY:
QUESTION
or
COMPLAINT

Message:
{message}
"""

    # Get the model response
    result = llm.invoke(prompt)
    classification = result.content.strip().upper()

    # Validate the output
    if classification not in {"QUESTION", "COMPLAINT"}:
        raise ValueError(f"Invalid classifier output: {classification}")

    return classification