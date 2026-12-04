from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    ROLE_CHOICES = (
        ("visitor", "Visitor"),
        ("student", "Student"),

    )


    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role =models.CharField(max_length=20, choices=ROLE_CHOICES, default="visitor")

    def __str__(self):

        return f"{self.user.username} - {self.role}" 


class Student(models.Model):
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE,null=True, blank=True)
    name = models.CharField(max_length=100,null=True, blank=True)
    subject = models.CharField(max_length=100,null=True, blank=True)
    image = models.ImageField(upload_to="students/",null=True, blank=True)
    grade_level = models.CharField(max_length=50,null=True, blank=True)


    def __str__(self):
        return self.name

