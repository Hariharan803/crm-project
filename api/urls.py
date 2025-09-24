from django.urls import path
from accounts.views import (
    UserListCreateAPIView, UserRetrieveUpdateDestroyAPIView,
    ContactListCreateAPIView, ContactRetrieveUpdateDestroyAPIView,
    LeadListCreateAPIView, LeadRetrieveUpdateDestroyAPIView,
    TaskListCreateAPIView, TaskRetrieveUpdateDestroyAPIView,
    UserLogListCreateAPIView, UserLogRetrieveUpdateDestroyAPIView
)

urlpatterns = [
    # Users
    path('users/', UserListCreateAPIView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserRetrieveUpdateDestroyAPIView.as_view(), name='user-detail'),

    # Contacts
    path('contacts/', ContactListCreateAPIView.as_view(), name='contact-list-create'),
    path('contacts/<int:pk>/', ContactRetrieveUpdateDestroyAPIView.as_view(), name='contact-detail'),

    # Leads
    path('leads/', LeadListCreateAPIView.as_view(), name='lead-list-create'),
    path('leads/<int:pk>/', LeadRetrieveUpdateDestroyAPIView.as_view(), name='lead-detail'),

    # Tasks
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDestroyAPIView.as_view(), name='task-detail'),

    # User Logs
    path('userlogs/', UserLogListCreateAPIView.as_view(), name='userlog-list-create'),
    path('userlogs/<int:pk>/', UserLogRetrieveUpdateDestroyAPIView.as_view(), name='userlog-detail'),
]
