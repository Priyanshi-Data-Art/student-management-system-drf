from django.db import models

# Create your models here.
class Subject(models.Model):
    Subject_name = models.CharField(max_length=20,unique=True)

    def __str__(self):
        return self.Subject_name

class course(models.Model):
    year_duration = [
        ('1 year','1 Year'),
        ('2 year','3 Year'),
        ('3 year','3 Year'),
        ('3 month','3 Month'),
        ('6 month','6 Month'),
    ]

    faculty_name = [
        ('krishna gopal','Krishna Gopal'),
        ('meera rani','Meera Rani'),
        ('saraswati ji','Saraswati ji')
    ]

    course_name = models.CharField(max_length=20)

    subject_details = models.ManyToManyField(Subject)

    course_duration =  models.CharField(
        choices = year_duration,
        max_length=10
    )


    course_fees =  models.IntegerField()


    course_faculity = models.CharField(choices=faculty_name)

    def __str__(self):
        return self.course_name