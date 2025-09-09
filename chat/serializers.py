from rest_framework import serializers
from .models import ChatRoom, Message, Membership
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class ChatRoomSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    member_count = serializers.SerializerMethodField()

    class Meta:
        model = ChatRoom
        fields = ['id', 'name', 'owner', 'created_at', 'member_count']

    def get_member_count(self, obj):
        return obj.mebers.count()

class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'room', 'sender', 'content', 'created_at']

class MembershipSerializer(serializers.ModelSerializer):
    user = UserSerializer

    class Meta:
        model = Membership
        fields = ['user', 'room', 'joined_at']                            