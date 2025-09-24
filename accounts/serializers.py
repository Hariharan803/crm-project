from rest_framework import serializers
from .models import User, Contact, Lead, Task, UserLog

# --- Accounts / Users ---
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role", "first_name", "last_name", "is_active"]

# --- Contacts ---
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ["id", "owner", "name", "email", "phone", "dateandtime"]

# --- Leads ---
class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = ["id", "contact", "title", "description", "status", "created_at", "updated_at"]

# --- Tasks ---
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "owner", "lead", "title", "description", "due_date", "priority", "completed", "created_at"]

# --- User Logs ---
class UserLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserLog
        fields = ["id", "user", "status", "department", "login_time", "log_info"]
