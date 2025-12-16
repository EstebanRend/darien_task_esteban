from rest_framework import serializers
from .models import Banco, Cliente, Credito


class BancoSerializer(serializers.ModelSerializer):
    
    total_clientes = serializers.IntegerField(source='clientes.count', read_only=True)
    total_creditos = serializers.IntegerField(source='creditos.count', read_only=True)
    
    class Meta:
        model = Banco
        fields = [
            'id',
            'nombre',
            'tipo',
            'direccion',
            'total_clientes',
            'total_creditos',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class ClienteSerializer(serializers.ModelSerializer):
    banco_nombre = serializers.CharField(source='banco.nombre', read_only=True)
    edad = serializers.IntegerField(read_only=True)
    total_creditos = serializers.IntegerField(source='creditos.count', read_only=True)
    
    class Meta:
        model = Cliente
        fields = [
            'id',
            'nombre_completo',
            'fecha_nacimiento',
            'edad',
            'nacionalidad',
            'direccion',
            'email',
            'telefono',
            'tipo_persona',
            'banco',
            'banco_nombre',
            'total_creditos',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['edad', 'created_at', 'updated_at']
    
    def validate_fecha_nacimiento(self, value):
        from datetime import date
        today = date.today()
        age = today.year - value.year
        if (today.month, today.day) < (value.month, value.day):
            age -= 1
        if age < 1 or age > 99:
            raise serializers.ValidationError(
                "La edad calculada debe estar entre 1 y 99 años."
            )
        return value


class CreditoSerializer(serializers.ModelSerializer):
    
    cliente_nombre = serializers.CharField(source='cliente.nombre_completo', read_only=True)
    banco_nombre = serializers.CharField(source='banco.nombre', read_only=True)
    monto_total_estimado = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )
    
    class Meta:
        model = Credito
        fields = [
            'id',
            'cliente',
            'cliente_nombre',
            'descripcion',
            'pago_minimo',
            'pago_maximo',
            'plazo_meses',
            'fecha_registro',
            'banco',
            'banco_nombre',
            'tipo_credito',
            'monto_total_estimado',
            'updated_at'
        ]
        read_only_fields = ['fecha_registro', 'updated_at']
    
    def validate(self, data):
        pago_minimo = data.get('pago_minimo')
        pago_maximo = data.get('pago_maximo')
        if pago_minimo and pago_maximo and pago_minimo > pago_maximo:
            raise serializers.ValidationError({
                'pago_minimo': 'El pago mínimo no puede ser mayor que el pago máximo.',
                'pago_maximo': 'El pago máximo no puede ser menor que el pago mínimo.'
            })
        return data


class CreditoDetailSerializer(CreditoSerializer):
    # Include full nested objects for detail view
    cliente = ClienteSerializer(read_only=True)
    banco = BancoSerializer(read_only=True)

