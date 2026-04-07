from django.urls import path
from . import views


urlpatterns = [
    # path('',views.index,name='index'),
    path('',views.tweet_list,name='tweet_list'),
    path('create/',views.tweet_create,name='tweet_create'),
    path('edit/<int:tweet_id>/',views.tweet_edit,name='tweet_edit'),
    path('delete/<int:tweet_id>/',views.tweet_delete,name='tweet_delete'),

    # authentication url
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

]