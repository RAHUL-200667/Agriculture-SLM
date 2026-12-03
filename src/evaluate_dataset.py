
import json
from pathlib import Path
from parser import parse_farmer_query

# Load dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "dataset" / "test_queries.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    test_data = json.load(file)

# Counters
correct_crop = 0
correct_category = 0
correct_entity = 0
correct_all = 0

language_results = {}

# Category evaluation
categories = [
    "crop_disease",
    "pest_management",
    "irrigation",
    "fertilizer",
    "government_scheme",
    "unknown"
]

category_stats = {}

for category in categories:
    category_stats[category] = {
        "tp": 0,
        "fp": 0,
        "fn": 0
    }

for item in test_data:
    question = item["question"]

    expected_crop = item["crop"]
    expected_category = item["category"]
    expected_entity = item["entity"]

    language = item["language"]

    prediction = parse_farmer_query(question)

    predicted_crop = prediction["crop"]
    predicted_category = prediction["query_category"]
    predicted_entity = prediction["specific_entity"]

    crop_ok = predicted_crop == expected_crop
    category_ok = predicted_category == expected_category
    entity_ok = predicted_entity == expected_entity

    if crop_ok:
        correct_crop += 1

    if category_ok:
        correct_category += 1

    if entity_ok:
        correct_entity += 1

    if crop_ok and category_ok and entity_ok:
        correct_all += 1

    # Update category TP, FP and FN
    if predicted_category == expected_category:
        category_stats[expected_category]["tp"] += 1
    else:
        category_stats[predicted_category]["fp"] += 1
        category_stats[expected_category]["fn"] += 1

    # Language-wise evaluation
    if language not in language_results:
        language_results[language] = {
            "total": 0,
            "correct": 0
        }

    language_results[language]["total"] += 1

    if crop_ok and category_ok and entity_ok:
        language_results[language]["correct"] += 1

# Overall accuracy
total = len(test_data)

print("\n========== DATASET EVALUATION ==========")
print("Total test questions:", total)

print("\n--- Overall Accuracy ---")
print("Crop Accuracy:", round(correct_crop / total * 100, 2), "%")
print("Category Accuracy:", round(correct_category / total * 100, 2), "%")
print("Entity Accuracy:", round(correct_entity / total * 100, 2), "%")
print("Exact Match Accuracy:", round(correct_all / total * 100, 2), "%")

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

# Precision, Recall and F1
print("\n--- Category-wise Precision, Recall and F1 ---")

f1_scores = []

for category, stats in category_stats.items():
    tp = stats["tp"]
    fp = stats["fp"]
    fn = stats["fn"]

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) > 0 else 0
    )

    f1_scores.append(f1)

    print("\nCategory:", category)
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1-Score:", round(f1, 4))

# Macro-F1
macro_f1 = sum(f1_scores) / len(f1_scores)

print("\n--- Final Macro-F1 Score ---")
print("Macro-F1:", round(macro_f1, 4))
print("Macro-F1 Percentage:", round(macro_f1 * 100, 2), "%")

print("\n========================================")
