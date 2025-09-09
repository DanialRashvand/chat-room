from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import ChatRoom, Message, Membership
from .serializers import ChatRoomSerializer, MessageSerializer, UserSerializer, MembershipSerializer
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

# Create your views here.
class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class ChatRoomList(generics.ListAPIView):
    serializer_class = ChatRoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ChatRoom.objects.filter(members=self.request.user)

    def perform_create(self, serializer):
        room = serializer.save(owner=self.request.user)
        Membership.objects.create(user=self.request.user, room=room)

class ChatRoomDetail(generics.RetrieveAPIView):
    queryset = ChatRoom.objects.all()
    serializer_class = ChatRoomSerializer
    permission_classes = [permissions.IsAuthenticated] 

    def get_queryset(self):
        return ChatRoom.objects.filter(members=self.request.user)

class MessageList(generics.ListAPIView):
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        room_id = self.kwargs['room_id']
        return Message.objects.filter(
            room_id=room_id,
            room__members=self.request.user
        ).order_by('created_at')

class JoinRoomView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def create(self, request, *args, **kwargs):
        room_id = kwargs.get('room_id')
        try:
            room = ChatRoom.objects.get(id=room_id)
            membership, created = Membership.objects.get_or_create(
                user=request.user, 
                room=room
            )
            if created:
                return Response({'status': 'joined room'}, status=status.HTTP_201_CREATED)
            else:
                return Response({'status': 'already a member'}, status=status.HTTP_200_OK)
        except ChatRoom.DoesNotExist:
            return Response({'error': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)                   
@login_required
def room_view(request, room_id):
    room = get_object_or_404(ChatRoom, id=room_id, members=request.user)
    messages = room.messages.all().order_by('created_at')[:50]
    return render(request, 'chat/room.html', {
        'room': room,
        'messages': messages
    })        