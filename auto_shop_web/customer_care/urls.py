from django.urls import path
from . import views


app_name = 'customer_care'


urlpatterns = [
    path('', views.index, name='index'),
    path('query/', views.handle_query, name='handle_query'),
]