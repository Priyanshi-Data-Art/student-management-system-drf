from django.shortcuts import render
from rest_framework import generics
from .models import Subject,course
from student.serializer import Subject_serializer,course_serializer_get,course_serializer_post
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
# Create your views here.
class Subject(generics.ListCreateAPIView):
    serializer_class = Subject_serializer
    queryset = Subject.objects.all()


@permission_classes([IsAuthenticated])
class Course_view(generics.ListCreateAPIView):
    queryset = course.objects.all()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return course_serializer_post
        return course_serializer_get