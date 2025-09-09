from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# Create your models here.

class ChatRoom(models.Model):
    name = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.Foreignkey(User, on_delete=models.CASCADE, related_name='owned_rooms')
    members = models.ManyToManyField(User, through='Membership', related_name='chat_room')

class Membership(models.Model):
    user = models.Foreignkey(User, on_delete=models.CASCADE)
    room = models.Foreignkey(ChatRoom, on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'room')

class Message(models.Model):
    room = models.Foreignkey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.Foreignkey(User, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.sender.username} in {self.room.name}: {self.content[:20]}'

    class Meta:
        ordering = ['created_at']
        
                   