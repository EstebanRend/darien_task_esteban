from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Banco, Cliente, Credito
from .serializers import (
    BancoSerializer,
    ClienteSerializer,
    CreditoSerializer,
    CreditoDetailSerializer
)
from .filters import BancoFilter, ClienteFilter, CreditoFilter


class BancoViewSet(viewsets.ModelViewSet):
    
    queryset = Banco.objects.all()
    serializer_class = BancoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = BancoFilter
    search_fields = ['nombre', 'direccion']
    ordering_fields = ['nombre', 'tipo', 'created_at']
    ordering = ['nombre']
    
    @action(detail=True, methods=['get'])
    def clientes(self, request, pk=None):
        banco = self.get_object()
        clientes = banco.clientes.all()
        serializer = ClienteSerializer(clientes, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def creditos(self, request, pk=None):
        banco = self.get_object()
        creditos = banco.creditos.all()
        serializer = CreditoSerializer(creditos, many=True)
        return Response(serializer.data)


class ClienteViewSet(viewsets.ModelViewSet):
    
    queryset = Cliente.objects.select_related('banco').all()
    serializer_class = ClienteSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ClienteFilter
    search_fields = ['nombre_completo', 'email', 'telefono']
    ordering_fields = ['nombre_completo', 'edad', 'created_at']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['get'])
    def creditos(self, request, pk=None):
        cliente = self.get_object()
        creditos = cliente.creditos.all()
        serializer = CreditoSerializer(creditos, many=True)
        return Response(serializer.data)


class CreditoViewSet(viewsets.ModelViewSet):
    
    queryset = Credito.objects.select_related('cliente', 'banco').all()
    serializer_class = CreditoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = CreditoFilter
    search_fields = ['descripcion', 'cliente__nombre_completo']
    ordering_fields = ['fecha_registro', 'pago_maximo', 'plazo_meses']
    ordering = ['-fecha_registro']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CreditoDetailSerializer
        return CreditoSerializer
    
    def perform_create(self, serializer):
        credito = serializer.save()
        # TODO: Move email sending to celery task for better performance
        try:
            self._send_credit_notification(credito)
        except Exception as e:
            print(f"Error sending email: {e}")
    
    def _send_credit_notification(self, credito):
        from django.core.mail import send_mail
        from django.conf import settings
        
        subject = f'Nuevo Crédito Registrado - {credito.get_tipo_credito_display()}'
        message = f"""
        Estimado/a {credito.cliente.nombre_completo},
        
        Se ha registrado un nuevo crédito a su nombre con los siguientes detalles:
        
        Tipo de Crédito: {credito.get_tipo_credito_display()}
        Descripción: {credito.descripcion}
        Banco: {credito.banco.nombre}
        Pago Mínimo: ${credito.pago_minimo}
        Pago Máximo: ${credito.pago_maximo}
        Plazo: {credito.plazo_meses} meses
        Monto Total Estimado: ${credito.monto_total_estimado}
        
        Para más información, por favor contacte a su banco.
        
        Saludos,
        Tu Crédito
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [credito.cliente.email],
            fail_silently=False,
        )

