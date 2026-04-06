from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Course
from .serializers import CourseSerializer
from .models import Lesson
from .serializers import LessonSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # teacher faqat o'z course'larini ko‘radi
        if user.role == 'teacher':
            return Course.objects.filter(teacher=user)

        # admin hammasini ko‘radi
        return Course.objects.all()

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)




class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated]