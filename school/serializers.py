from rest_framework import serializers
from .models  import (Program, Subject, Event, Teacher, FeedbackUser, Grade, Review, Testimonial)
from django.contrib.auth.models import User
from rest_framework.authtoken.views import Token



class FeedbackUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackUser
        fields = ["id", "name", "email"]
        
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"

class ReviewSerializer(serializers.ModelSerializer):
    user = FeedbackUserSerializer(read_only=True)
    class Meta:
        model = Review
        fields = "__all__"

class ProgramSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)   
    teacher_name  = serializers.PrimaryKeyRelatedField(queryset= Teacher.objects.all(),  source="teacher", write_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Program
        fields = "__all__" 


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"   


class TestimonialSerializer(serializers.ModelSerializer):
    user = FeedbackUserSerializer(read_only=True)
    class Meta:
        model = Testimonial
        fields = "__all__"



class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = "__all__"        


class GradeSerializer(serializers.ModelSerializer):
    subject = SubjectSerializer(read_only=True)
    subject_id = serializers.PrimaryKeyRelatedField(queryset=Subject.objects.all(), source="subject",write_only=True)

    class Meta:
        model = Grade
        fields = "__all__"


