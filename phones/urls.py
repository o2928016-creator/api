from django.urls import path
from .views import PhoneListCreateView, PhoneDetailView

urlpatterns = [
    path('phones/', PhoneListCreateView.as_view()),
    path('phones/<int:pk>/', PhoneDetailView.as_view()),
]
