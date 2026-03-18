def get_ai_response(prompt):
    try:
        sector = prompt.split("for ")[1].split(" sector")[0].capitalize()

        return {
            "summary": f"The {sector} sector in India is experiencing steady growth driven by market demand and innovation.",

            "trends": [
                "Increased adoption of digital technologies",
                "Government initiatives supporting sector growth",
                "Rising consumer demand"
            ],

            "opportunities": [
                "Expansion into emerging markets",
                "Investment and startup growth",
                "Technological innovation"
            ],

            "risks": [
                "Regulatory and policy changes",
                "High competition",
                "Economic uncertainties"
            ]
        }

    except Exception:
        return {
            "summary": "Analysis could not be generated",
            "trends": [],
            "opportunities": [],
            "risks": []
        }