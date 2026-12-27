from rest_framework import serializers

from .models import Chat, Message


class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = [
            "id",
            "sender",
            "text",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "sender",
            "created_at",
        ]


class ChatSerializer(serializers.ModelSerializer):

    messages = MessageSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Chat
        fields = [
            "id",
            "title",
            "created_at",
            "messages",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "messages",
        ]


class SendMessageSerializer(serializers.Serializer):

    text = serializers.CharField(
        min_length=1,
        max_length=5000
    )

    def validate_text(self, value):
        text = value.strip()

        if not text:
            raise serializers.ValidationError(
                "Message text cannot be empty."
            )

        return text
