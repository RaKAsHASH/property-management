from django.urls import path

from . import views

urlpatterns = [
    path("properties", views.PropertyListCreateView.as_view()),
    path("properties/<int:property_id>", views.PropertyDetailView.as_view()),
    path("properties/<int:property_id>/units", views.PropertyUnitCreateView.as_view()),
    path("units", views.UnitListView.as_view()),
]

