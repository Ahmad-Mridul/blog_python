from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name='index'),
    path('blogs/details/<str:pk>',views.details,name='details'),
    path('blogs',views.blogs,name='blogs')
]
