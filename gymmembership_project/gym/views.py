from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import gym

# Create your views here.
class gymListView(ListView):
    model = gym
    template_name = 'gym/gym_list.html'
    context_object_name = 'gyms'

class gymCreateView(CreateView):
    model = gym
    template_name = 'gym/gym_form.html'
    fields = '__all__'
    success_url = reverse_lazy('gym_list')

class gymUpdateView(UpdateView):
    model = gym
    template_name = 'gym/gym_form.html'
    fields = '__all__'
    success_url = reverse_lazy('gym_list')

class gymDeleteView(DeleteView):
    model = gym
    template_name = 'gym/gym_delete.html'
    success_url = reverse_lazy('gym_list')