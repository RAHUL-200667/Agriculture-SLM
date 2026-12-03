
import json
from answer_generator import generate_answer

# Load test dataset
with open("../dataset/task2_test_cases.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)

total = len(test_cases)

correct = 0
correct_answers = 0
correct_abstentions = 0
false_answers = 0
missed_answers = 0
word_limit_passed = 0

print("===================================")
print(" TASK 2 DETAILED EVALUATION")
print("===================================")

for index, test in enumerate(test_cases, start=1):

    result = generate_answer(
        test["question"],
        test["reference"]
    )

    expected = test["expected_abstained"]
    actual = result["abstained"]

    answer_words = len(result["answer"].split())
    word_limit_ok = answer_words <= 80

    if expected == actual:
        status = "PASS"
        correct += 1
    else:
        status = "FAIL"

    if expected and actual:
        correct_abstentions += 1

    elif not expected and not actual:
        correct_answers += 1

    elif expected and not actual:
        false_answers += 1

    elif not expected and actual:
        missed_answers += 1

    if word_limit_ok:
        word_limit_passed += 1

    print(f"\nTest {index}: {status}")
    print("Language:", test["language"])
    print("Question:", test["question"])
    print("Expected abstained:", expected)
    print("Actual abstained:", actual)
    print("Answer words:", answer_words)
    print("80-word limit:", "PASS" if word_limit_ok else "FAIL")

# Calculate metrics
accuracy = (correct / total) * 100 if total else 0
word_accuracy = (word_limit_passed / total) * 100 if total else 0

print("\n===================================")
print(" TASK 2 EVALUATION SUMMARY")
print("===================================")

print("Total test cases:", total)
print("Correct decisions:", correct)
print("Incorrect decisions:", total - correct)

print("\nDecision breakdown:")
print("Correct answers:", correct_answers)
print("Correct abstentions:", correct_abstentions)
print("False answers:", false_answers)
print("Missed answers:", missed_answers)

print("\nPerformance:")
print(f"Abstention decision accuracy: {accuracy:.2f}%")
print(f"80-word limit compliance: {word_accuracy:.2f}%")

print("\nNote: Results are based on manually authored test cases.")
