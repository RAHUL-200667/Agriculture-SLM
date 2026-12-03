
import re
import json


# Step 1: Crop keywords
CROP_KEYWORDS = {
    "wheat": ["wheat", "gehu", "gehun", "गेहूं"],
    "rice": ["rice", "dhan", "paddy", "chawal", "धान", "चावल"],
    "maize": ["maize", "makka", "corn", "मक्का"],
    "cotton": ["cotton", "kapas", "कपास"],
    "tomato": ["tomato", "tamatar", "टमाटर"],
    "potato": ["potato", "aloo", "आलू"],
    "mustard": ["mustard", "sarson", "सरसों"]
}


# Step 2: Query category keywords
CATEGORY_KEYWORDS = {

    "crop_disease": [
        "yellow leaves", "yellow", "peele patte",
        "patte peele", "peele", "disease",
        "rog", "bimari", "spots", "धब्बे",
        "धब्बा", "पत्ते पीले", "रोग", "बीमारी"
    ],


    "pest_management": [
        "insect", "insects", "pest", "pests",
        "keeda", "keede", "kida", "kide",
        "sundi", "कीड़ा", "कीड़े",
        "कीट", "इल्ली"
    ],

    # "irrigation": [
    #     "water", "irrigation", "pani",
    #     "sinchai", "पानी", "सिंचाई"
    # ],

    "irrigation": [
        "water", "irrigation", "irrigate",
        "irrigating", "irrigated",
        "pani", "paani", "sinchai",
        "पानी", "सिंचाई"
    ],

    "fertilizer": [
        "fertilizer", "khad", "urea",
        "nitrogen", "खाद", "यूरिया"
    ],

    "government_scheme": [
        "pm kisan", "pm-kisan", "scheme",
        "yojana", "subsidy", "योजना"
    ]
}


# Step 3: Clean farmer query
def clean_query(query):
    query = query.lower()
    query = re.sub(r"\s+", " ", query)
    return query.strip()


# # Step 4: Identify crop
# def identify_crop(query):
#     for crop, keywords in CROP_KEYWORDS.items():
#         for keyword in keywords:
#             if keyword in query:
#                 return crop

#     return "unknown"


# # Step 5: Identify query category
# def identify_category(query):
#     for category, keywords in CATEGORY_KEYWORDS.items():
#         for keyword in keywords:
#             if keyword in query:
#                 return category

#     return "unknown"


# # Step 6: Identify specific entity
# def identify_entity(query):

#     entity_keywords = [
#         "yellow leaves", "peele patte", "patte peele",
#         "spots", "धब्बे", "धब्बा",
#         "insects", "insect",
#         "keeda", "keede", "kida", "kide",
#         "sundi", "इल्ली", "pest",
#         "कीड़ा", "कीड़े", "कीट",
#         "khad", "urea", "nitrogen", "fertilizer",
#         "water", "pani",
#         "पानी", "खाद", "यूरिया",
#         "rog", "bimari", "रोग", "बीमारी"
#     ]

#     for entity in entity_keywords:
#         if entity in query:
#             return entity

#     return "unknown"



# Step 4: Identify crop
def identify_crop(query):
    query = query.lower().strip()

    for crop, keywords in CROP_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in query:
                return crop

    return "unknown"


# Step 5: Identify query category
def identify_category(query):
    query = query.lower().strip()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in query:
                return category

    return "unknown"


# Step 6: Identify specific entity
def identify_entity(query):
    query = query.lower().strip()

    entity_keywords = [
        "yellow leaves", "peele patte", "patte peele",
        "spots", "धब्बे", "धब्बा",
        "insects", "insect",
        "keeda", "keede", "kida", "kide",
        "sundi", "इल्ली", "pest",
        "कीड़ा", "कीड़े", "कीट",
        "khad", "urea", "nitrogen", "fertilizer",
        "water", "irrigate", "irrigation",
        "irrigating", "irrigated", "pani", "paani",
        "sinchai", "सिंचाई",
        "पानी", "खाद", "यूरिया",
        "rog", "bimari", "रोग", "बीमारी"
    ]

    for entity in entity_keywords:
        if entity in query:
            return entity

    return "unknown"


# Step 7: Main parser
def parse_farmer_query(query):

    cleaned_query = clean_query(query)

    result = {
        "crop": identify_crop(cleaned_query),
        "query_category": identify_category(cleaned_query),
        "specific_entity": identify_entity(cleaned_query)
    }

    return result


# Step 8: Run program
if __name__ == "__main__":

    print("===================================")
    print(" AGRICULTURE FARMER QUERY PARSER")
    print("===================================")

    farmer_query = input("\nEnter farmer question: ")

    result = parse_farmer_query(farmer_query)

    print("\nParser Output:")
    print(json.dumps(result, indent=4, ensure_ascii=False))
