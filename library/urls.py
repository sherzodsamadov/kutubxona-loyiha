from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.book_list, name="book_list"),
    path("books/add/", views.book_create, name="book_create"),
    path("login/", auth_views.LoginView.as_view(template_name="library/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]