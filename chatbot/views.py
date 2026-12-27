from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Chat, Message
from .serializers import (
    ChatSerializer,
    MessageSerializer,
    SendMessageSerializer,
)


def get_placeholder_reply(user_text):
    return (
        "This is a temporary reply. The AI service is not "
        "connected yet, so I cannot answer about events. "
        f"You asked: {user_text}"
    )


class ChatListView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        chats = Chat.objects.filter(user=request.user)
        serializer = ChatSerializer(chats, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = ChatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class ChatDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, chat_id):
        chat = get_object_or_404(
            Chat,
            id=chat_id,
            user=request.user
        )
        serializer = ChatSerializer(chat)

        return Response(serializer.data)


class SendMessageView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, chat_id):
        chat = get_object_or_404(
            Chat,
            id=chat_id,
            user=request.user
        )

        serializer = SendMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        text = serializer.validated_data['text']

        user_message = Message.objects.create(
            chat=chat,
            sender='user',
            text=text
        )

        reply_text = get_placeholder_reply(text)

        bot_message = Message.objects.create(
            chat=chat,
            sender='bot',
            text=reply_text
        )

        if not chat.title:
            chat.title = text[:50]
            chat.save()

        return Response(
            {
                "user_message": MessageSerializer(user_message).data,
                "bot_message": MessageSerializer(bot_message).data,
            },
            status=status.HTTP_201_CREATED
        )
