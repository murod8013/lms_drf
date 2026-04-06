from django.contrib.auth import get_user_model

User = get_user_model()


def get_user_by_id(user_id):
    return User.objects.filter(id=user_id).first()


def get_user_by_email(email):
    return User.objects.filter(email=email).first()


def get_students():
    return User.objects.filter(role='student')


def get_teachers():
    return User.objects.filter(role='teacher')


def get_active_users():
    return User.objects.filter(is_active=True)