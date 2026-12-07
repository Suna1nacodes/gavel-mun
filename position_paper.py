from data import COUNTRIES

def build_position_paper(country: str, topic: str):
    info = COUNTRIES.get(country)
    topic_data = info["topics"].get(topic)
    facts = topic_data["facts"]
    solution = topic_data["solutions"][0]

    paper = f"""DELEGATION OF {country.upper()}
COMMITTEE: General Assembly
TOPIC: {topic.upper()}
SOURCE: {topic_data['source']}

I. BACKGROUND

{topic_data['position']} {facts[0]}. {facts[1]}.

II. COUNTRY POSITION

{country} believes that this issue requires international cooperation, not blame. Our position is based on facts, not politics. We have consistently supported dialogue and practical solutions.

III. PROPOSED SOLUTIONS

1. {solution}
2. {topic_data['solutions'][1] if len(topic_data['solutions']) > 1 else 'Strengthen international cooperation through the 【entity-United Nations¦canonical_name=United Nations】'}
3. Create a transparent monitoring system to track progress

IV. CONCLUSION

{country} stands ready to work with all delegations to find a fair and lasting solution. We call on all member states to act with responsibility and urgency.

Submitted by:
Delegation of {country}
"""

    return {
        "country": country,
        "topic": topic,
        "paper": paper,
        "word_count": len(paper.split())
    }