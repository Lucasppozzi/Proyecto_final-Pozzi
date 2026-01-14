from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('about/', views.about, name='about'),
    path('pages/', views.PostList.as_view(), name='post_list'),
    path('pages/<int:pk>/', views.PostDetail.as_view(), name='post_detail'),
    path('pages/crear/', views.PostCreate.as_view(), name='post_create'),
    path('pages/editar/<int:pk>/', views.PostUpdate.as_view(), name='post_update'),
    path('pages/borrar/<int:pk>/', views.PostDelete.as_view(), name='post_delete'),
    path('login/', views.login_request, name='login'),
    path('register/', views.register, name='signup'),
    path('logout/', views.logout_request, name='logout'),
    path('mensajes/bandeja/', views.bandeja_entrada, name='bandeja'),
    path('mensajes/enviar/', views.enviar_mensaje, name='enviar_mensaje'),
]