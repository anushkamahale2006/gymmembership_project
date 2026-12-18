from rest_framework import serializers
from .models import gym

class gymSerializer(serializers.ModelSerializer):
    class Meta:
        model = gym
        fields = '__all__'