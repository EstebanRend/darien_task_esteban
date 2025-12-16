from django.contrib import admin
from django.utils.html import format_html
from .models import Banco, Cliente, Credito


@admin.register(Banco)
class BancoAdmin(admin.ModelAdmin):
    
    list_display = ['nombre', 'tipo', 'total_clientes', 'total_creditos', 'created_at']
    list_filter = ['tipo', 'created_at']
    search_fields = ['nombre', 'direccion']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'tipo', 'direccion')
        }),
        ('Metadatos', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def total_clientes(self, obj):
        count = obj.clientes.count()
        return format_html('<strong>{}</strong>', count)
    total_clientes.short_description = 'Clientes'
    
    def total_creditos(self, obj):
        count = obj.creditos.count()
        return format_html('<strong>{}</strong>', count)
    total_creditos.short_description = 'Créditos'


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    
    list_display = [
        'nombre_completo',
        'email',
        'edad',
        'tipo_persona',
        'banco',
        'total_creditos',
        'created_at'
    ]
    list_filter = ['tipo_persona', 'banco', 'created_at']
    search_fields = ['nombre_completo', 'email', 'telefono']
    readonly_fields = ['edad', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Información Personal', {
            'fields': ('nombre_completo', 'fecha_nacimiento', 'edad', 'nacionalidad')
        }),
        ('Información de Contacto', {
            'fields': ('email', 'telefono', 'direccion')
        }),
        ('Información Financiera', {
            'fields': ('tipo_persona', 'banco')
        }),
        ('Metadatos', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def total_creditos(self, obj):
        count = obj.creditos.count()
        if count > 0:
            return format_html('<span style="color: green;"><strong>{}</strong></span>', count)
        return count
    total_creditos.short_description = 'Créditos'


@admin.register(Credito)
class CreditoAdmin(admin.ModelAdmin):
    
    list_display = [
        'descripcion',
        'cliente',
        'tipo_credito',
        'banco',
        'pago_minimo',
        'pago_maximo',
        'plazo_meses',
        'monto_estimado',
        'fecha_registro'
    ]
    list_filter = ['tipo_credito', 'banco', 'fecha_registro']
    search_fields = ['descripcion', 'cliente__nombre_completo', 'cliente__email']
    readonly_fields = ['fecha_registro', 'updated_at', 'monto_estimado']
    date_hierarchy = 'fecha_registro'
    
    fieldsets = (
        ('Información del Crédito', {
            'fields': ('cliente', 'banco', 'tipo_credito', 'descripcion')
        }),
        ('Detalles Financieros', {
            'fields': ('pago_minimo', 'pago_maximo', 'plazo_meses', 'monto_estimado')
        }),
        ('Metadatos', {
            'fields': ('fecha_registro', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def monto_estimado(self, obj):
        monto = obj.monto_total_estimado
        return format_html('<strong>${:,.2f}</strong>', monto)
    monto_estimado.short_description = 'Monto Total Estimado'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('cliente', 'banco')
