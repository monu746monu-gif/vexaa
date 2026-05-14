import time
from intent import extract_intent

# -------------------------
# STATE CONTROL (IMPORTANT)
# -------------------------
is_processing = False


# -------------------------
# MOCK FUNCTIONS (replace with yours)
# -------------------------
def detect_wake_word():
    """
    Replace this with your openWakeWord logic.
    Must return True when 'hey vexa' is detected.
    """
    # your real wakeword detection here
    return True  # placeholder for testing


def record_and_transcribe():
    """
    Replace this with your whisper recording pipeline.
    Should return final text string.
    """
    text = input("Simulated Whisper Text: ")
    return text


# -------------------------
# MAIN LOOP
# -------------------------
print("Listening for wake word...")

while True:

    if is_processing:
        time.sleep(0.2)
        continue

    # 1. Wake word detection
    wake_detected = detect_wake_word()

    if wake_detected:
        is_processing = True

        print("\nWake word detected!")
        print("Recording command...")

        # 2. Record + Transcribe
        text = record_and_transcribe()

        print("\nRAW TEXT:", text)

        # 3. Intent extraction
        intent_data = extract_intent(text)

        print("\n🧠 INTENT DEBUG:")
        print(intent_data)

        # 4. Simulated response
        print("\nI am here. What would you like me to do next?")

        # 5. Cooldown before next wake cycle
        time.sleep(2)

        is_processing = False