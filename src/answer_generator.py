
import json
import re

STOP_WORDS = {
    "the", "is", "are", "am", "a", "an", "in", "on",
    "of", "to", "for", "and", "or", "how", "what",
    "when", "why", "which", "should", "can", "do",
    "me", "hai", "hain", "ka", "ki", "ke", "kya",
    "kab", "kaise", "aur", "ko", "mein", "se",
    "please", "tell", "about", "my",
    "में", "की", "के", "का", "है", "हैं", "क्या",
    "कब", "कैसे", "और", "को", "से", "करें",
    "करनी", "चाहिए", "फसल", "कौन", "सा", "पर"
}

# Different words with similar agricultural meaning
KEYWORD_ALIASES = {
    "irrigate": "irrigation",
    "irrigating": "irrigation",
    "irrigated": "irrigation",
    "water": "irrigation",
    "pani": "irrigation",
    "paani": "irrigation",
    "sinchai": "irrigation",
    "पानी": "irrigation",
    "सिंचाई": "irrigation",
    "khad": "fertilizer",
    "fertiliser": "fertilizer",
    "urea": "fertilizer",
    "खाद": "fertilizer",
    "यूरिया": "fertilizer"
}

# Crop names mapped to standard English names
CROP_ALIASES = {
    "wheat": "wheat",
    "gehu": "wheat",
    "gehun": "wheat",
    "गेहूं": "wheat",

    "rice": "rice",
    "dhan": "rice",
    "paddy": "rice",
    "धान": "rice",

    "maize": "maize",
    "makka": "maize",
    "मक्का": "maize",

    "cotton": "cotton",
    "kapas": "cotton",
    "कपास": "cotton",

    "tomato": "tomato",
    "tamatar": "tomato",
    "टमाटर": "tomato",

    "potato": "potato",
    "aloo": "potato",
    "आलू": "potato",

    "mustard": "mustard",
    "sarson": "mustard",
    "सरसों": "mustard"
}


def tokenize(text):
    return re.findall(r"[a-zA-Z]+|[\u0900-\u097F]+", text.lower())


def identify_crop(text):
    words = tokenize(text)

    for word in words:
        if word in CROP_ALIASES:
            return CROP_ALIASES[word]

    return None


def get_keywords(text):
    words = tokenize(text)
    keywords = set()

    for word in words:
        if word in STOP_WORDS or len(word) <= 1:
            continue

        if word in CROP_ALIASES:
            continue

        word = KEYWORD_ALIASES.get(word, word)
        keywords.add(word)

    return keywords


def abstain_response():
    return {
        "answer": "I don't know. The provided source does not contain enough relevant information.",
        "abstained": True,
        "human_help": "Please contact your nearest KVK or Kisan Call Centre."
    }


def generate_answer(question, reference):

    question = question.strip()
    reference = reference.strip()

    if not question or not reference:
        return abstain_response()

    if len(reference.split()) < 5:
        return abstain_response()

    # Check crop consistency
    question_crop = identify_crop(question)
    reference_crop = identify_crop(reference)

    if question_crop and reference_crop:
        if question_crop != reference_crop:
            return abstain_response()

    # Check question-reference keyword relevance
    question_keywords = get_keywords(question)
    reference_keywords = get_keywords(reference)

    common_keywords = question_keywords.intersection(reference_keywords)

    if not common_keywords:
        return abstain_response()

    # Return information only from the supplied reference
    answer = " ".join(reference.split()[:80])

    return {
        "answer": answer,
        "abstained": False,
        "human_help": "For further guidance, please contact your nearest KVK or Kisan Call Centre."
    }


if __name__ == "__main__":

    print("===================================")
    print(" AGRICULTURE SOURCE-BASED ASSISTANT")
    print("===================================")

    farmer_question = input("\nEnter farmer question: ")

    print("\nEnter trusted agriculture reference information:")
    reference_text = input("> ")

    result = generate_answer(farmer_question, reference_text)

    print("\nAssistant Response:")
    print(json.dumps(result, indent=4, ensure_ascii=False))
