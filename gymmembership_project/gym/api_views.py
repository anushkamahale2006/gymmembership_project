from rest_framework import viewsets
from .models import gym
from .serializers import gymSerializer

class gymViewSet(viewsets.ModelViewSet):
    queryset = gym.objects.all()
    serializer_class = gymSerializer