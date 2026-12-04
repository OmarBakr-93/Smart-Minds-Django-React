from django.shortcuts import render
from .models import Profile, Student
from .serializers import ProfileSerializer, StudentSerializer, UserSerializer
from django.contrib.auth.models import User
from rest_framework import viewsets,permissions

# Create your views here.

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Profile.objects.filter(user=user)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes  = [permissions.IsAuthenticated]



