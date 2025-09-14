# making the model only care about HAPPY, NEUTRAL, SAD, SURPRISE
EMOTION_MAP = {
    "happy": "happy",
    "joy": "happy",
    "neutral": "neutral",
    "sad": "sad",
    "surprise": "surprise",
}

def map_emotion(dominant: str) -> str:
    key = (dominant or "").strip().lower()
    return EMOTION_MAP.get(key, "other")