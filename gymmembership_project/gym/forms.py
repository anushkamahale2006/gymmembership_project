from django import forms
from .models import gym

class gymForm(forms.ModelForm):
    class Meta:
        model = gym
        fields = "__all__"