
import json

# Import functions from our two Python files
from parser import parse_farmer_query
from answer_generator import generate_answer


print("==========================================")
print("       AGRICULTURE AI FARMER ASSISTANT")
print("==========================================")

# Step 1: Get farmer question
farmer_question = input("\nEnter your farming question: ")

# Step 2: Parse farmer question
parsed_result = parse_farmer_query(farmer_question)

print("\n--- FARMER QUERY ANALYSIS ---")
print(json.dumps(parsed_result, indent=4, ensure_ascii=False))

# Step 3: Get reference information
print("\nEnter trusted agriculture reference information:")
reference_text = input("> ")

# Step 4: Generate source-based answer
answer_result = generate_answer(farmer_question, reference_text)

print("\n--- AGRICULTURE ASSISTANT RESPONSE ---")
print(json.dumps(answer_result, indent=4, ensure_ascii=False))

print("\n==========================================")
print("             END OF RESPONSE")
print("==========================================")
