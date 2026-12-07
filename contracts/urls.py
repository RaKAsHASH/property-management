from django.urls import path

from . import views

urlpatterns = [
    path("contracts", views.ContractListCreateView.as_view()),
]
