from rest_framework import serializers
from .models import Myuser
from django.contrib.auth.models import User


class UserSer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields='__all__'
    def create(self,validated):
        return User.objects.create_user(**validated)