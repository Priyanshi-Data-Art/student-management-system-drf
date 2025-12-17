from django.db import models
from Course.models import course,Subject
# Create your models here.

class student_data(models.Model):
    Name = models.CharField(max_length=10)
    Enrollment = models.IntegerField()
    Section = models.CharField(max_length=1)
    Selected_course_detail = models.ForeignKey(course,on_delete=models.CASCADE)
    

    def __str__(self):
        return self.Name