def get_language_code(language_name):
    languages = {
        "english": "en",
        "tamil": "ta"
    }
    
    return languages.get(language_name.lower())