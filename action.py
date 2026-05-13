import os

def run_action(data):

    intent = data.get("intent")

    if intent == "create_reminder":
        task = data.get("task")
        time = data.get("time")

        print(f"Reminder set: {task} at {time}")

        os.system(f'say "Reminder set for {task} at {time}"')


    elif intent == "create_todo":
        task = data.get("task")

        print(f"Todo added: {task}")
        os.system(f'say "Todo added {task}"')


    elif intent == "create_meeting":
        title = data.get("title")
        time = data.get("time")

        print(f"Meeting scheduled: {title} at {time}")
        os.system(f'say "Meeting scheduled at {time}"')


    else:
        print("Unknown intent")
        os.system('say "I did not understand that"')