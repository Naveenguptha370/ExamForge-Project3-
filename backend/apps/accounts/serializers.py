from rest_framework import serializers
from .models import User, UserActivityLog

class UserSerializer(serializers.ModelSerializer):
    """Class `UserSerializer` implementation."""
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'role', 'phone', 'is_active', 'must_change_password',
            'created_at', 'updated_at', 'password'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        else:
            user.set_password('ExamForge@2026')
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class UserActivityLogSerializer(serializers.ModelSerializer):
    """Class `UserActivityLogSerializer` implementation."""
    username = serializers.CharField(source='user.username', read_only=True)
    user_role = serializers.CharField(source='user.role', read_only=True)

    class Meta:
        model = UserActivityLog
        fields = '__all__'


class ChangePasswordSerializer(serializers.Serializer):
    """Class `ChangePasswordSerializer` implementation."""
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, min_length=6)
