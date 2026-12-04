from django.shortcuts import render
from rest_framework import viewsets,permissions
from django.contrib.auth.models import User
from .serializers import  (
    ProgramSerializer, SubjectSerializer, EventSerializer, TeacherSerializer, FeedbackUserSerializer,
    TestimonialSerializer, GradeSerializer, ReviewSerializer
)
from .models import  Program, Subject, Event, Teacher, FeedbackUser, Testimonial, Student, Grade, Review


# Create your views here.

class ProgramViewSet(viewsets.ModelViewSet):
    queryset = Program.objects.all()
    serializer_class = ProgramSerializer


class EventViewSet(viewsets.ModelViewSet):

    queryset = Event.objects.all()
    serializer_class = EventSerializer



class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = FeedbackUser.objects.all()
    serializer_class = FeedbackUserSerializer


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.all().order_by("-created_at")
    serializer_class = TestimonialSerializer
    permission_classes  = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
            feedback_user, created =FeedbackUser.objects.get_or_create(email = self.request.data.get("email"), defaults={"name":self.request.data.get("name")})
            serializer.save(user=feedback_user)


class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes  = [permissions.IsAuthenticated]    



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes  = [permissions.IsAuthenticated] 


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes  = [permissions.IsAuthenticated]  







