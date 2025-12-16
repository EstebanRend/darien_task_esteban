from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import BancoViewSet, ClienteViewSet, CreditoViewSet
from . import views

router = DefaultRouter()
router.register(r'bancos', BancoViewSet, basename='banco')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'creditos', CreditoViewSet, basename='credito')

app_name = 'core'

urlpatterns = [
    path('api/', include(router.urls)),
    path('', views.index, name='index'),
    path('bancos/', views.banco_list, name='banco_list'),
    path('bancos/crear/', views.banco_create, name='banco_create'),
    path('bancos/<int:pk>/editar/', views.banco_edit, name='banco_edit'),
    path('bancos/<int:pk>/eliminar/', views.banco_delete, name='banco_delete'),
    
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/crear/', views.cliente_create, name='cliente_create'),
    path('clientes/<int:pk>/editar/', views.cliente_edit, name='cliente_edit'),
    path('clientes/<int:pk>/eliminar/', views.cliente_delete, name='cliente_delete'),
    
    path('creditos/', views.credito_list, name='credito_list'),
    path('creditos/crear/', views.credito_create, name='credito_create'),
    path('creditos/<int:pk>/editar/', views.credito_edit, name='credito_edit'),
    path('creditos/<int:pk>/eliminar/', views.credito_delete, name='credito_delete'),
]

