from django.urls import path

from . import views

urlpatterns = [
    path('', views.runoob),
    path('getSelectedNode', views.getSelectedNode),
    path('test', views.test),
]
