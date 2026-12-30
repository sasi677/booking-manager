from django.urls import path

from bookings import views

urlpatterns = [
    path("", views.booking_list, name="list"),
    path("new/", views.booking_form, name="new"),
    path("<int:pk>/edit/", views.booking_form, name="edit"),
    path("<int:pk>/delete/", views.booking_delete, name="delete"),
]
