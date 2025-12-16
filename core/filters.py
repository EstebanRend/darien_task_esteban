import django_filters
from .models import Banco, Cliente, Credito


class BancoFilter(django_filters.FilterSet):
    
    nombre = django_filters.CharFilter(lookup_expr='icontains')
    tipo = django_filters.ChoiceFilter(choices=Banco.TIPO_CHOICES)
    
    class Meta:
        model = Banco
        fields = ['nombre', 'tipo']


class ClienteFilter(django_filters.FilterSet):
    
    nombre_completo = django_filters.CharFilter(lookup_expr='icontains')
    email = django_filters.CharFilter(lookup_expr='icontains')
    tipo_persona = django_filters.ChoiceFilter(choices=Cliente.TIPO_PERSONA_CHOICES)
    banco = django_filters.NumberFilter()
    edad_min = django_filters.NumberFilter(field_name='edad', lookup_expr='gte')
    edad_max = django_filters.NumberFilter(field_name='edad', lookup_expr='lte')
    
    class Meta:
        model = Cliente
        fields = ['nombre_completo', 'email', 'tipo_persona', 'banco']


class CreditoFilter(django_filters.FilterSet):
    
    descripcion = django_filters.CharFilter(lookup_expr='icontains')
    tipo_credito = django_filters.ChoiceFilter(choices=Credito.TIPO_CREDITO_CHOICES)
    banco = django_filters.NumberFilter()
    cliente = django_filters.NumberFilter()
    pago_minimo_min = django_filters.NumberFilter(field_name='pago_minimo', lookup_expr='gte')
    pago_minimo_max = django_filters.NumberFilter(field_name='pago_minimo', lookup_expr='lte')
    pago_maximo_min = django_filters.NumberFilter(field_name='pago_maximo', lookup_expr='gte')
    pago_maximo_max = django_filters.NumberFilter(field_name='pago_maximo', lookup_expr='lte')
    plazo_meses_min = django_filters.NumberFilter(field_name='plazo_meses', lookup_expr='gte')
    plazo_meses_max = django_filters.NumberFilter(field_name='plazo_meses', lookup_expr='lte')
    fecha_desde = django_filters.DateFilter(field_name='fecha_registro', lookup_expr='gte')
    fecha_hasta = django_filters.DateFilter(field_name='fecha_registro', lookup_expr='lte')
    
    class Meta:
        model = Credito
        fields = ['tipo_credito', 'banco', 'cliente']

