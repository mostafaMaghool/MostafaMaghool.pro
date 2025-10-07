from django.urls import path
from . import views
from .views import HomeView


urlpatterns = [
    # path('portfolio/', views.project_list, name='project_list'),
    # path('portfolio/<slug:slug>/', views.project_detail, name='project_detail'),
    # path('',views.home_view),
    path('', HomeView.as_view(),name='home'),

    # path('en/',views.en_view),
    path('blog/',views.blog_view,name='blog'),

]
