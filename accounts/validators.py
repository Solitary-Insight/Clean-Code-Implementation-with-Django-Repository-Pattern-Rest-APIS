from rest_framework import serializers


class UserCreateValidator(serializers.Serializer):
    username = serializers.CharField(
        required=True,
        allow_blank=False,
        min_length=3,
        max_length=50,
        error_messages={
            "required": "Username is required.",
            "blank": "Username cannot be empty.",
            "min_length": "Username must be at least 3 characters long.",
            "max_length": "Username cannot exceed 50 characters."
        }
    )

    email = serializers.EmailField(
        required=True,
        allow_blank=False,
        error_messages={
            "required": "Email is required.",
            "blank": "Email cannot be empty.",
            "invalid": "Please provide a valid email address."
        }
    )

    password = serializers.CharField(
        required=True,
        allow_blank=False,
        min_length=6,
        write_only=True,
        error_messages={
            "required": "Password is required.",
            "blank": "Password cannot be empty.",
            "min_length": "Password must be at least 6 characters long."
        }
    )

    def validate_email(self, value):
        return value.strip().lower()

    def validate_username(self, value):
        value = value.strip()

        if " " in value:
            raise serializers.ValidationError(
                "Username cannot contain spaces."
            )

        return value
    
class UserLoginValidator(serializers.Serializer):
    email = serializers.EmailField(
        required=True,
        allow_blank=False,
        error_messages={
            "required": "Email is required.",
            "blank": "Email cannot be empty.",
            "invalid": "Please provide a valid email address."
        }
    )

    password = serializers.CharField(
        required=True,
        allow_blank=False,
        write_only=True,
        error_messages={
            "required": "Password is required.",
            "blank": "Password cannot be empty."
        }
    )

    def validate_email(self, value):
        return value.strip().lower()