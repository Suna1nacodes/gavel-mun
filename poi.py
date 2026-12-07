POI_QUESTIONS = {
    "Climate Change": [
        "Delegate, how will your country PAY for this solution? Be specific.",
        "Delegate, your country is also a polluter. Why should we trust you?",
        "Delegate, what if rich countries refuse to pay? What is Plan B?",
        "Delegate, your solution sounds good on paper, but how will you enforce it?",
        "Delegate, can you name ONE real example where your solution worked?"
    ],
    "Human Rights": [
        "Delegate, does your country actually follow human rights at home?",
        "Delegate, you talk about sovereignty, but what about victims?",
        "Delegate, how do you respond to reports from 【entity-Amnesty International¦canonical_name=Amnesty International】?",
        "Delegate, if your ally violates rights, will you still defend them?",
        "Delegate, what is your country doing RIGHT NOW, not in future?"
    ]
}

def get_random_poi(topic: str):
    import random
    questions = POI_QUESTIONS.get(topic, POI_QUESTIONS["Climate Change"])
    return random.choice(questions)