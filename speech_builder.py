from data import COUNTRIES
from humanizer import make_human
from roman_urdu import get_roman_urdu

def build_speech(country: str, topic: str, tone: str = "Diplomatic"):
    info = COUNTRIES.get(country)
    if not info:
        return {"error": f"Country {country} not found. Try Pakistan, India, USA, China, UK, Saudi Arabia, Russia."}

    topic_data = info["topics"].get(topic)
    if not topic_data:
        return {"error": f"Topic {topic} not found for {country}. Try Climate Change or Human Rights."}

    fact1 = topic_data["facts"][0]
    fact2 = topic_data["facts"][1] if len(topic_data["facts"]) > 1 else fact1
    solution = topic_data["solutions"][0]

    # HOOK - First line, must grab attention
    if tone == "Aggressive":
        hook = f"Let's be honest. {fact1}. And still the world does nothing."
    elif tone == "Emotional":
        hook = f"Imagine losing your home overnight. For millions in {country}, this is not imagination. {fact2}."
    else:
        # Diplomatic
        hook = f"{country} believes in dialogue. But dialogue needs facts. {fact1}."

    # BODY - Position + Solution
    body = f"Our position is clear: {topic_data['position']} We propose: {solution}."

    # CLOSE - Strong ending
    if tone == "Aggressive":
        close = "The time for speeches is over. The time for action is now."
    elif tone == "Emotional":
        close = f"We ask you, not as delegates, but as human beings. Stand with {country}. Thank you."
    else:
        close = f"{country} stands ready to work with all of you. Thank you."

    # FULL SPEECH
    full = f"{hook} {body} {close}"

    # Make it HUMAN - Remove AI words
    human = make_human(full)

    # Roman Urdu version (for Pakistan for now)
    roman_urdu = get_roman_urdu(country, topic)

    word_count = len(human.split())

    return {
        "country": country,
        "topic": topic,
        "tone": tone,
        "speech": human,
        "hook": hook,
        "body": body,
        "close": close,
        "facts": topic_data["facts"],
        "solutions": topic_data["solutions"],
        "allies": info["allies"],
        "source": topic_data["source"],
        "roman_urdu": roman_urdu,
        "word_count": word_count,
        "estimated_time_sec": round(word_count / 2.2)
    }