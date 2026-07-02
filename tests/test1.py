from src.main import process_message


def test_complaint_handling():
    complaint = (
        "I am very angry. My claim was rejected because I was not informed properly "
        "and this is unacceptable."
    )

    result = process_message(complaint)

    print("\n--- COMPLAINT TEST ---")
    print("Input:", complaint)
    print("\nOutput:")
    print(result)


if __name__ == "__main__":
    test_complaint_handling()