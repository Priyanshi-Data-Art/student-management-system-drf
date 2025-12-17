from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.Student_data.as_view()),
    path('private/subject',views.Subject.as_view()),
]
