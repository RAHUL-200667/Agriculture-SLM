
import json
from pathlib import Path
from parser import parse_farmer_query

# Load independent test dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "dataset" / "independent_test_queries.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    test_data = json.load(file)

total = len(test_data)

correct_crop = 0
correct_category = 0
correct_entity = 0
correct_exact = 0

language_results = {}
errors = []

for item in test_data:
    question = item["question"]

    expected_crop = item["crop"]
    expected_category = item["category"]
    expected_entity = item["entity"]
    language = item["language"]

    prediction = parse_farmer_query(question)

    crop_ok = prediction["crop"] == expected_crop
    category_ok = prediction["query_category"] == expected_category
    entity_ok = prediction["specific_entity"] == expected_entity

    if crop_ok:
        correct_crop += 1

    if category_ok:
        correct_category += 1

    if entity_ok:
        correct_entity += 1

    exact_ok = crop_ok and category_ok and entity_ok

    if exact_ok:
        correct_exact += 1
    else:
        errors.append({
            "question": question,
            "expected": {
                "crop": expected_crop,
                "category": expected_category,
                "entity": expected_entity
            },
            "predicted": prediction
        })

    if language not in language_results:
        language_results[language] = {
            "total": 0,
            "correct": 0
        }

    language_results[language]["total"] += 1

    if exact_ok:
        language_results[language]["correct"] += 1

# Print results
print("\n====== INDEPENDENT TEST RESULTS ======")
print("Total questions:", total)

print("\n--- Accuracy ---")
print("Crop Accuracy:", round(correct_crop / total * 100, 2), "%")
print("Category Accuracy:", round(correct_category / total * 100, 2), "%")
print("Entity Accuracy:", round(correct_entity / total * 100, 2), "%")
print("Exact Match Accuracy:", round(correct_exact / total * 100, 2), "%")

print("\n--- Language-wise Exact Match ---")

for language, result in language_results.items():
    accuracy = result["correct"] / result["total"] * 100

    print(
        language,
        ":",
        round(accuracy, 2),
        "% (",
        result["correct"],
        "/",
        result["total"],
        ")"
    )

print("\n--- Incorrect Predictions ---")

for error in errors:
    print("\nQuestion:", error["question"])
    print("Expected:", error["expected"])
    print("Predicted:", error["predicted"])

print("\nTotal incorrect:", len(errors))
print("\n======================================")
