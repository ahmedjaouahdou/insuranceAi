from complaint_agent import analyze_complaint, create_response
from question_agent import answer_question
from database.database import save_complaint
from monitor_agent import run_monitoring
from supervisor_agent import escalate_to_supervisor
from classifier import classify


def process_message(message):

    mail_type = classify(message)

    # ==========================
    # QUESTION
    # ==========================
    if mail_type == "QUESTION":

        answer = answer_question(message)

        return {
            "type": "QUESTION",
            "response": answer
        }


    # ==========================
    # COMPLAINT
    # ==========================

    analysis = analyze_complaint(message)

    response = create_response(
        message,
        analysis
    )
    standardized_severity = analysis.severity.upper()


    save_complaint({
        "text": message,
        "severity": standardized_severity,
        "category": analysis.category,
        "resolved": False
    })


    return {
        "type": "COMPLAINT",
        "severity": standardized_severity,
        "category": analysis.category,
        "response": response["answer"]
    }



def run_daily_monitoring():

    report = run_monitoring()

    if report["status"] == "ALARM":

        escalation_result = escalate_to_supervisor(
            report=report["report"]
        )

        return {
            "monitoring": report,
            "email": escalation_result
        }


    return report



if __name__ == "__main__":

    print("\n--- TEST QUESTION ---")

    print(
        process_message(
            "Why did my insurance premium increase?"
        )
    )


    print("\n--- TEST COMPLAINT ---")

    print(
        process_message(
            "the fees that i need to pay increased drastically and i am very angry"
        )
    )


    print("\n--- RUN MONITORING ---")

    print(
        run_daily_monitoring()
    )