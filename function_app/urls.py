from django.urls import path
from . import views
urlpatterns = [
    path('show/', views.show),
    path('register/', views.register),
    path('show/<int:id>/', views.show_individual),
    path('update/<int:id>/', views.update),
    path('delete/<int:id>/', views.delete),
]
