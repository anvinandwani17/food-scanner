def generate_advice(food):
    tips = {
        "apple": "Eating apples daily improves gut health and boosts immunity.",
        "banana": "Bananas are great pre-workout snacks due to high potassium.",
        "orange": "Oranges help improve skin and immunity with Vitamin C.",
        "broccoli": "Broccoli supports detox and is rich in fiber.",
        "carrot": "Carrots improve vision and skin health."
    }

    return tips.get(food, "Eat balanced meals and stay healthy!")