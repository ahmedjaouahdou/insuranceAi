from src.main import process_message


def test_question_answering():
    question = "Why can an insurance claim be rejected?"

    response = process_message(question)

    print("\n--- QUESTION TEST ---")
    print("Q:", question)
    print("\nA:", response)


if __name__ == "__main__":
    test_question_answering()