import requests

def get_question(class_level, subject):
    difficulty_map = {
        "6": "easy", "7": "easy",
        "8": "medium", "9": "medium",
        "10": "hard", "11": "hard", "12": "hard"
    }

    difficulty = difficulty_map.get(class_level, "easy")

    url = (
        f"https://opentdb.com/api.php?"
        f"amount=10&category=17&difficulty={difficulty}&type=multiple"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        return data.get("results", [])
    except:
        return []
