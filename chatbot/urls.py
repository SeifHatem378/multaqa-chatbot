from django.urls import path

from .views import (
    ChatDetailView,
    ChatListView,
    SendMessageView,
)

urlpatterns = [
    path('', ChatListView.as_view(), name='chat-list'),
    path('<int:chat_id>/', ChatDetailView.as_view(), name='chat-detail'),
    path(
        '<int:chat_id>/messages/',
        SendMessageView.as_view(),
        name='send-message'
    ),
]
