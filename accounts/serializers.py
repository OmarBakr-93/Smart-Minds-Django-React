from rest_framework import serializers
from .models  import  Profile, Student
from django.contrib.auth.models import User
from rest_framework.authtoken.views import Token
from school.serializers import GradeSerializer

class  UserSerializer(serializers.ModelSerializer):
    token = serializers.SerializerMethodField()
    class Meta:
        model =User
        fields =["id", "username", "first_name", "last_name", "email", "password","token"]

        extra_kwargs = {"password": {
            "write_only":True,
            "required":True
        }}

    def get_token(self, obj):
        token, _ = Token.objects.get_or_create(user=obj)
        return token.key


    def create (self, validated_data)  :
        user =    User.objects.create_user(**validated_data)
        Token.objects.create(user=user)
        Profile.objects.create(user=user)
        return user


class StudentSerializer(serializers.ModelSerializer):
    grades = GradeSerializer(many=True,read_only=True)
    class Meta:
        model = Student
        fields = ["id", "name", "grade_level", "grades"]

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'user', 'role']


