from django.shortcuts import render
from rest_framework import generics
from .serializer import student_serializer_post,Subject_serializer,student_serializer_get
from .models import student_data
from Course.views import Subject,Course_view
from django.http import request
from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes
# Create your views here.

# @permission_classes([AllowAny])
# class Student_data(generics.ListCreateAPIView):
#     queryset = student_data.objects.all()

#     def get_serializer_class(self):
#         if self.request.method == 'POST':
#             return student_serializer_post
#         return student_serializer_get
    


class Student_data(generics.ListCreateAPIView):
    queryset = student_data.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return student_serializer_post
        return student_serializer_get

