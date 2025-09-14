def color_for_emotion(e: str):
    if e == "happy":
        return (0, 255, 0)
    if e == "neutral":
        return (255, 255, 0)
    if e == "sad":
        return (255, 0, 0)
    if e == "surprise":
        return (255, 0, 255)
    return (0, 255, 255)