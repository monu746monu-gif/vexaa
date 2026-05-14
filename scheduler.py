from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import time
import os
from pync import Notifier

scheduler = BackgroundScheduler()
scheduler.start()

def run_task(task):

    print(f"Executing task: {task}")

    Notifier.notify(task, title="Vexa Reminder")
    os.system(f'say "{task}"')


def add_reminder(task, run_time):
    """
    run_time format: datetime object
    """

    scheduler.add_job(
        run_task,
        "date",
        run_date=run_time,
        args=[task]
    )

    print(f"Scheduled: {task} at {run_time}")