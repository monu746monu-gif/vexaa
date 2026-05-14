import os
from pync import Notifier

def run_action(data):

    intent = data.get("intent")

    if intent == "create_reminder":
        task = data.get("task")
        time = data.get("time")

        print(f"Reminder set: {task} at {time}")

        Notifier.notify(
            f"{task}",
            title="Vexa Reminder"
        )

        os.system(f'say "Reminder set for {task}"')