from django.urls import path
from .views import (
    gymListView, 
    gymCreateView, 
    gymUpdateView, 
    gymDeleteView
)

urlpatterns = [
    path('', gymListView.as_view(), name='gym_list'),
    path('create/', gymCreateView.as_view(), name='gym_create'),   
    path('update/<int:pk>/', gymUpdateView.as_view(), name='gym_update'),
    path('delete/<int:pk>/', gymDeleteView.as_view(), name='gym_delete'),
]