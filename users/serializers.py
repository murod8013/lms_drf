from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    role = serializers.ChoiceField(choices=User.Role.choices, write_only=True)

    class Meta:
        model = User
        fields = ['email', 'phone', 'password', 'role', 'first_name', 'last_name']

    def create(self, validated_data):
        role = validated_data.pop('role')

        user = User.objects.create_user(
            email=validated_data['email'],
            phone=validated_data.get('phone'),
            password=validated_data['password'],
            role=role,
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
        )
        return user