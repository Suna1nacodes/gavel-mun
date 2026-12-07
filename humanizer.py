AI_WORDS = {
    "delve": "look at",
    "crucial": "important",
    "furthermore": "also",
    "moreover": "also",
    "in conclusion": "so",
    "esteemed delegates": "everyone",
    "profound privilege": "chance",
    "pressing issue": "big problem",
}

def make_human(text: str) -> str:
    result = text
    for ai_word, human_word in AI_WORDS.items():
        result = result.replace(ai_word, human_word)
        result = result.replace(ai_word.capitalize(), human_word.capitalize())
    return result