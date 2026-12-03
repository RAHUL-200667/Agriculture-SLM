
from parser import parse_farmer_query


# Step 1: Test dataset
# Each question has its correct expected output.

TEST_DATA = [

    {
        "question": "gehu me peele patte kyu ho rhe h",
        "crop": "wheat",
        "category": "crop_disease",
        "entity": "peele patte"
    },

    {
        "question": "dhan me keede lag gaye",
        "crop": "rice",
        "category": "pest_management",
        "entity": "keede"
    },

    {
        "question": "makka me pani kab dena hai",
        "crop": "maize",
        "category": "irrigation",
        "entity": "pani"
    },

    {
        "question": "tamatar me khad kitna dena hai",
        "crop": "tomato",
        "category": "fertilizer",
        "entity": "khad"
    },

    {
        "question": "cotton me insects lag gaye",
        "crop": "cotton",
        "category": "pest_management",
        "entity": "insects"
    },

    {
        "question": "aloo me urea kab dena chahiye",
        "crop": "potato",
        "category": "fertilizer",
        "entity": "urea"
    },

    {
        "question": "mustard crop needs water",
        "crop": "mustard",
        "category": "irrigation",
        "entity": "water"
    },

    {
        "question": "rice leaves have spots",
        "crop": "rice",
        "category": "crop_disease",
        "entity": "spots"
    },

    {
        "question": "wheat needs fertilizer",
        "crop": "wheat",
        "category": "fertilizer",
        "entity": "fertilizer"
    },

    {
        "question": "makka me sundi lag gayi",
        "crop": "maize",
        "category": "pest_management",
        "entity": "sundi"
    }

]


# Step 2: Evaluate parser
def evaluate_parser():

    total = len(TEST_DATA)

    crop_correct = 0
    category_correct = 0
    entity_correct = 0
    exact_correct = 0

    print("\n========== PARSER EVALUATION ==========")

    for test in TEST_DATA:

        question = test["question"]

        # Get parser prediction
        prediction = parse_farmer_query(question)

        # Check each field
        crop_match = prediction["crop"] == test["crop"]

        category_match = (
            prediction["query_category"] == test["category"]
        )

        entity_match = (
            prediction["specific_entity"] == test["entity"]
        )

        if crop_match:
            crop_correct += 1

        if category_match:
            category_correct += 1

        if entity_match:
            entity_correct += 1

        if crop_match and category_match and entity_match:
            exact_correct += 1

        # Display individual result
        status = "PASS" if (
            crop_match and category_match and entity_match
        ) else "FAIL"

        print("\nQuestion:", question)
        print("Predicted:", prediction)
        print("Expected crop:", test["crop"])
        print("Expected category:", test["category"])
        print("Expected entity:", test["entity"])
        print("Status:", status)

    # Step 3: Calculate accuracy
    crop_accuracy = (crop_correct / total) * 100
    category_accuracy = (category_correct / total) * 100
    entity_accuracy = (entity_correct / total) * 100
    exact_accuracy = (exact_correct / total) * 100

    # Step 4: Display final report
    print("\n========== FINAL RESULTS ==========")

    print("Total test questions:", total)

    print("Crop accuracy:", round(crop_accuracy, 2), "%")

    print("Category accuracy:", round(category_accuracy, 2), "%")

    print("Entity accuracy:", round(entity_accuracy, 2), "%")

    print("Exact match accuracy:", round(exact_accuracy, 2), "%")


# Step 5: Run evaluation
if __name__ == "__main__":
    evaluate_parser()
