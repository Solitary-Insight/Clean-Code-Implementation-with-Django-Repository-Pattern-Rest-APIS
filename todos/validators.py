from rest_framework import serializers

class TodoCreateValidator(serializers.Serializer):
    title = serializers.CharField(
        required=True,
        allow_blank=False,
        error_messages={
            "required": "Title is required.",
            "blank": "Title cannot be empty."
        }
    )

    description = serializers.CharField(
        required=True,
        allow_blank=False,
        error_messages={
            "required": "Description is required.",
            "blank": "Description cannot be empty."
        }
    )