from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import *
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=get_user_model()
        fields='__all__'


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=employees_data
        fields='__all__'

class ProfileDetailSerializer(serializers.ModelSerializer):
    payroll = serializers.SerializerMethodField('get_payroll')
    username = serializers.SerializerMethodField('get_username')

    def get_username(self,obj):
        return obj.user.username

    def get_payroll(self,obj):
        payroll=payroll_data.objects.filter(user=obj.user).first()
        serialized=PayrollSerializer(payroll).data
        return serialized


    class Meta:
        model=employees_data
        fields='__all__'

class PayrollSerializer(serializers.ModelSerializer):
    class Meta:
        model=payroll_data
        fields='__all__'

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model=attendence_data
        fields='__all__'

class AttendanceProfileSerializer(serializers.ModelSerializer):
    profile=serializers.SerializerMethodField("get_profile")
    
    def get_profile(self,obj):
        serilizer=ProfileSerializer(obj.employees_data).data
        return serilizer


    class Meta:
        model=attendence_data
        fields='__all__'


class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model=leave_data
        fields='__all__'

class LeaveDetailsSerializer(serializers.ModelSerializer):
    profile=serializers.SerializerMethodField('get_profile')

    def get_profile(self,obj):
        profile_data=employees_data.objects.get(user=obj.user)
        serilizer=ProfileSerializer(profile_data).data
        return serilizer

    class Meta:
        model=leave_data
        fields='__all__'

class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model=complaint_data
        fields='__all__'

class ComplaintDetailSerializer(serializers.ModelSerializer):
    profile=serializers.SerializerMethodField('get_profile')

    def get_profile(self,obj):
        profile_obj=employees_data.objects.get(user=obj.user)
        serializer=ProfileSerializer(profile_obj)
        return serializer.data

    class Meta:
        model=complaint_data
        fields='__all__'

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model=assets_data
        fields='__all__'

class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model=Announcements
        fields='__all__'

class HolidaySerializer(serializers.ModelSerializer):
    class Meta:
        model=Holidays
        fields='__all__'

# The below code is for the resume processing section

class ConsultancyUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultancyUser
        fields = ['id', 'name', 'email', 'username', 'phone', 'total_resumes', 'created_at', 'updated_at', 'image']
        read_only_fields = ['total_resumes', 'created_at', 'updated_at']

class ConsultancyUserCreateSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = ConsultancyUser
        fields = ['id', 'name', 'email', 'username', 'phone', 'password', 'confirm_password', 'role']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwords don't match")
        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

class ResumeSerializer(serializers.ModelSerializer):
    consultancy_user_details = serializers.SerializerMethodField('get_consultancy_user')
    
    def get_consultancy_user(self, obj):
        return {
            'username': obj.consultancy_user.username,
            'name': obj.consultancy_user.name,
            'email': obj.consultancy_user.email
        }
        
    class Meta:
        model = Resume
        fields = '__all__'
        read_only_fields = ['added_date', 'updated_date']

