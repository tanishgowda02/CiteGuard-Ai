import sys
import os

# Let Python find the src/ folder when running from root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.rag import ask_citeguard

TEST_CASES = [
    {
        "question": "What are the standard core working hours?",
        "expected_text": "10:00 AM",
        "expected_page": "Page 1",
    },
    {
        "question": "Which days are employees expected in the Bengaluru office?",
        "expected_text": "Tuesday",
        "expected_page": "Page 1",
    },
    {
        "question": "How many days of annual paid leave do employees get?",
        "expected_text": "18",
        "expected_page": "Page 2",
    },
    {
        "question": "How many days of unused annual leave can be carried forward?",
        "expected_text": "6",
        "expected_page": "Page 2",
    },
    {
        "question": "What is the meal allowance per day for travel?",
        "expected_text": "1,200",
        "expected_page": "Page 3",
    },
    {
        "question": "How soon must security incidents be reported?",
        "expected_text": "2 hours",
        "expected_page": "Page 4",
    },
    {
        "question": "What is the paternity leave policy?",
        "expected_text": "Not found in the provided documents.",
        "expected_page": None,
    },
    {
        "question": "What is the company gym reimbursement limit?",
        "expected_text": "Not found in the provided documents.",
        "expected_page": None,
    },
]


def run_eval():
    passed = 0
    total = len(TEST_CASES)

    print("=== Running CiteGuard Evaluation ===\n")
    for i, tc in enumerate(TEST_CASES, start=1):
        result = ask_citeguard(tc["question"])
        answer = result["answer"]

        text_ok = tc["expected_text"].lower() in answer.lower()
        page_ok = (
            True
            if tc["expected_page"] is None
            else tc["expected_page"].lower() in answer.lower()
        )
        ok = text_ok and page_ok
        if ok:
            passed += 1

        status = "PASS" if ok else "FAIL"
        print(f"[{status}] Q{i}: {tc['question']}")
        print(f"       A: {answer}\n")

    score = (passed / total) * 100
    print(f"Final Score: {passed}/{total} ({score:.0f}%)")


if __name__ == "__main__":
    run_eval()