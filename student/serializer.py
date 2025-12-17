from rest_framework import serializers
from .models import student_data,Subject,course


class Subject_serializer(serializers.ModelSerializer):
    
    class Meta:
        model = Subject
        fields = ["id","Subject_name"]

class course_serializer_post(serializers.ModelSerializer):
    class Meta:
        model = course
        fields = "__all__"

class course_serializer_get(serializers.ModelSerializer):
    subject_details = Subject_serializer(many=True)
    class Meta:
        model = course
        fields = ['course_name','course_duration','course_fees','course_faculity','subject_details']

    

class student_serializer_post(serializers.ModelSerializer):
    Selected_course_detail =  serializers.SlugRelatedField(
        queryset = course.objects.all(),
        slug_field = "course_name"
    )

    class Meta:
        model = student_data
        fields = "__all__"

class student_serializer_get(serializers.ModelSerializer):
    Selected_course_detail = course_serializer_get(read_only=True)

    class Meta:
        model = student_data
        fields = ['Name','Enrollment','Section','Selected_course_detail']
