from store import views
from django.urls import path

urlpatterns = [
    path('register/', views.registerUser, name="register"),
    path('login/', views.login_view, name='login_view'),
    path('customer_dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('logout/', views.logout_view, name='logout_view')
]