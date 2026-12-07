ROMAN_URDU_SPEECHES = {
    "Pakistan": {
        "Climate Change": "Assalam-o-Alaikum. Main Pakistan ki numainda hoon. Mera mulk duniya ka 1 percent se bhi kam pollution karta hai, lekin sab se zyada nuksan hum uthate hain. 2022 ke sailab mein 33 million log beghar ho gaye. Ab waqt aa gaya hai ke ameer mulk apna wada poora karein. Shukriya.",
        "Human Rights": "Assalam-o-Alaikum. Main Pakistan ki numainda hoon. Hum 1.4 million Afghan refugees ko apne mulk mein jagah de chuke hain. Insani haqooq ka matlab hai izzat, na ke dabao. Hum baat-cheet par yaqeen rakhte hain, pabandiyon par nahi. Shukriya."
    }
}

def get_roman_urdu(country: str, topic: str):
    return ROMAN_URDU_SPEECHES.get(country, {}).get(topic, "Roman Urdu speech is coming soon for this country. For now, try Pakistan - Climate Change.")