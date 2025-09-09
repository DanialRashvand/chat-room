from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('users/', views.UserList.as_view(), name='user-list'),
    path('rooms/', views.ChatRoomList.as_view(), name='room-list'),
    path('rooms/<int:pk>/', views.ChatRoomDetail.as_view(), name='room-detail'),
    path('rooms/<int:room_id>/messages/', views.MessageList.as_view(), name='message-list'),
    path('rooms/<int:room_id>/join/', views.JoinRoomView.as_view(), name='join-room'),
    path('room/<int:room_id>/', views.room_view, name='chat-room'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]