from django.urls import path,include
from . import views
urlpatterns = [
    path("",views.login, name= 'login'),
    path("signup/",views.signup, name= 'signup'),
    path("home/<int:userid>/", views.submit_form, name='home'),
    path("logout", views.logout, name='logout'),
    path("store/<int:userid>/",views.store, name="store")
]