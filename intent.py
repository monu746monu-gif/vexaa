import re

def extract_intent(text):

    text = text.lower()

    # REMINDER
    if "remind" in text or "reminder" in text:
        time_match = re.search(r"\b\d{1,2}\s*(am|pm)\b", text)

        return {
            "intent": "create_reminder",
            "task": text,
            "time": time_match.group() if time_match else "unspecified"
        }

    # MEETING
    if "meeting" in text:
        time_match = re.search(r"\b\d{1,2}\s*(am|pm)\b", text)

        return {
            "intent": "create_meeting",
            "title": "meeting",
            "time": time_match.group() if time_match else "unspecified"
        }

    # TODO
    return {
        "intent": "create_todo",
        "task": text
    }