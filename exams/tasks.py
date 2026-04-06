
from celery import shared_task

@shared_task
def monthly_exam_reminder():
    print("Teachers, create monthly exam!")