from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('invoice/<int:sale_id>/', views.invoice, name='invoice'), 
]
