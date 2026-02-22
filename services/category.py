def detect_category(text):
    categories = {
        "Sports": ["match", "cricket", "football", "tournament"],
        "Politics": ["election", "government", "minister"],
        "Technology": ["AI", "software", "technology"],
        "Business": ["market", "stock", "economy"],
        "Health": ["hospital", "disease", "health"]
    }

    text = text.lower()

    for category, words in categories.items():
        for word in words:
            if word.lower() in text:
                return category

    return "General"