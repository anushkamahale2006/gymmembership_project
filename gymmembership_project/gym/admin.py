from django.contrib import admin
from .models import gym

# Register your models here.
admin.site.register(gym)
admin.site.site_header = "Gym Membership Admin"
class GymAdmin(admin.ModelAdmin):
    class meta:
        model = gym
        fields = '__all__'