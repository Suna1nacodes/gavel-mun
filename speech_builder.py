from data import COUNTRIES
from humanizer import make_human

def build_speech(country: str, topic: str, tone: str = "Diplomatic"):
    info = COUNTRIES.get(country)
    topic_data = info["topics"].get(topic)
    fact1 = topic_data["facts"][0]
    fact2 = topic_data["facts"][1]
    solution = topic_data["solutions"][0]

    if tone == "Aggressive":
        hook = f"Let's be honest. {fact1}. And still the world does nothing."
    elif tone == "Emotional":
        hook = f"Imagine losing your home overnight. For millions in {country}, this is not imagination. {fact2}."
    else:
        hook = f"{country} believes in dialogue. But dialogue needs facts. {fact1}."

    body = f"Our position is clear: {topic_data['position']} We propose: {solution}."
    close = "The time for speeches is over. The time for action is now." if tone == "Aggressive" else f"{country} stands ready to work with all of you. Thank you."
    full = f"{hook} {body} {close}"
    human = make_human(full)
    return {
        "country": country, "topic": topic, "tone": tone,
        "speech": human, "facts": topic_data["facts"],
        "solutions": topic_data["solutions"], "allies": info["allies"],
        "source": topic_data["source"],
        "word_count": len(human.split()),
        "estimated_time_sec": round(len(human.split()) / 2.2)
    }