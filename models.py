from django.conf import settings
from django.db import models


class Chat(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='chats'
    )

    title = models.CharField(
        max_length=200,
        blank=True,
        default=''
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Chat {self.id} - {self.user.email}"

    class Meta:
        db_table = 'chats'
        ordering = ['-created_at']


class Message(models.Model):

    SENDER_CHOICES = (
        ('user', 'User'),
        ('bot', 'Bot'),
    )

    chat = models.ForeignKey(
        Chat,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    sender = models.CharField(
        max_length=10,
        choices=SENDER_CHOICES
    )

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.text[:50]}"

    class Meta:
        db_table = 'messages'
        ordering = ['created_at']
