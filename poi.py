import random

POI_QA = {
    "Climate Change": [
        {
            "q": "Delegate, how will your country PAY for this solution? Be specific.",
            "a": "Good answer: Name a real fund. Example: 'Through the Loss and Damage Fund, plus our national climate budget. Pakistan already allocated funds for flood recovery in 2023. We are not asking for charity, we are asking for what was promised.'"
        },
        {
            "q": "Delegate, your country is also a polluter. Why should we trust you?",
            "a": "Good answer: Admit + pivot. 'Yes, every country pollutes. But Pakistan pollutes less than 1 percent and suffers the most. That is why we have moral authority to speak. We are not denying our part, we are asking for fairness.'"
        },
        {
            "q": "Delegate, what if rich countries refuse to pay? What is Plan B?",
            "a": "Good answer: Show Plan B. 'Plan B is South-South cooperation. Pakistan will partner with China and Saudi Arabia on solar and flood protection. We will not wait for rich countries while our people drown.'"
        },
        {
            "q": "Delegate, your solution sounds good on paper, but how will you enforce it?",
            "a": "Good answer: Give a mechanism. 'Through transparent reporting to the 【entity-United Nations¦canonical_name=United Nations】 every year, with public data. If a country fails, it loses access to climate funds. No report, no money.'"
        },
        {
            "q": "Delegate, can you name ONE real example where your solution worked?",
            "a": "Good answer: Give one real example. 'Yes. In 2022, after floods, Pakistan rebuilt 2 million homes with community-led rebuilding. It worked because local people led it, not foreign consultants.'"
        }
    ],
    "Human Rights": [
        {
            "q": "Delegate, does your country actually follow human rights at home?",
            "a": "Good answer: Do not get defensive. 'No country is perfect, including ours. But we host 1.4 million refugees and we are working on reforms. We come here to improve, not to pretend we are perfect.'"
        },
        {
            "q": "Delegate, you talk about sovereignty, but what about victims?",
            "a": "Good answer: Balance. 'Victims matter most. That is why we support dialogue and help for victims, not sanctions that hurt ordinary people. Sanctions punish victims, not leaders.'"
        },
        {
            "q": "Delegate, how do you respond to reports from 【entity-Amnesty International¦canonical_name=Amnesty International】?",
            "a": "Good answer: Respect + question. 'We read all reports seriously. But reports must be based on ground facts, not politics. We invite Amnesty to visit and see the full picture.'"
        },
        {
            "q": "Delegate, if your ally violates rights, will you still defend them?",
            "a": "Good answer: Principle first. 'We defend principles, not people. If any ally violates rights, we will say it privately and publicly. Friendship does not mean silence.'"
        },
        {
            "q": "Delegate, what is your country doing RIGHT NOW, not in future?",
            "a": "Good answer: Give a NOW action. 'Right now, we are providing education to refugee children, we are rebuilding flood areas, and we are in dialogue with the Human Rights Council.'"
        }
    ]
}

def get_random_poi(topic: str):
    questions = POI_QA.get(topic, POI_QA["Climate Change"])
    return random.choice(questions)