from django.urls import path
from .views import register_view, chat_view, edit_message, delete_message, restore_message

urlpatterns = [
    path("", register_view, name="register"),
    path("chat/", chat_view, name="chat"),
    path("edit/<int:msg_id>/", edit_message, name="edit"),
    path("delete/<int:msg_id>/", delete_message, name="delete"),
    path("restore/<int:msg_id>/", restore_message, name="restore"),
]