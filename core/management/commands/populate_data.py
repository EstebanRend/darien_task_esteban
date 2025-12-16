"""
Management command to populate the database with sample data.
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date
from decimal import Decimal
from core.models import Banco, Cliente, Credito


class Command(BaseCommand):
    help = 'Populate database with sample data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Populating database with sample data...')
        
        # Create Bancos
        bancos_data = [
            {'nombre': 'Banco Nacional de Panamá', 'tipo': 'GOBIERNO', 'direccion': 'Vía España, Ciudad de Panamá'},
            {'nombre': 'Banco General', 'tipo': 'PRIVADO', 'direccion': 'Calle 50, Torre Banco General'},
            {'nombre': 'Banistmo', 'tipo': 'PRIVADO', 'direccion': 'Avenida Balboa, Edificio Banistmo'},
            {'nombre': 'Caja de Ahorros', 'tipo': 'GOBIERNO', 'direccion': 'Vía Brasil, Plaza Edison'},
        ]
        
        bancos = []
        for data in bancos_data:
            banco, created = Banco.objects.get_or_create(
                nombre=data['nombre'],
                defaults=data
            )
            bancos.append(banco)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created banco: {banco.nombre}'))
        
        # Create Clientes
        clientes_data = [
            {
                'nombre_completo': 'Juan Carlos Pérez Martínez',
                'fecha_nacimiento': date(1985, 3, 15),
                'nacionalidad': 'Panameña',
                'direccion': 'Calle 50, Edificio Plaza, Apto 5B',
                'email': 'juan.perez@example.com',
                'telefono': '+507 6000-1234',
                'tipo_persona': 'NATURAL',
                'banco': bancos[0]
            },
            {
                'nombre_completo': 'María Fernanda López García',
                'fecha_nacimiento': date(1990, 7, 22),
                'nacionalidad': 'Panameña',
                'direccion': 'Vía España, Torre Empresarial, Piso 10',
                'email': 'maria.lopez@example.com',
                'telefono': '+507 6000-5678',
                'tipo_persona': 'NATURAL',
                'banco': bancos[1]
            },
            {
                'nombre_completo': 'Roberto Antonio Sánchez Díaz',
                'fecha_nacimiento': date(1982, 11, 8),
                'nacionalidad': 'Panameña',
                'direccion': 'Avenida Balboa, Residencial Mar del Sur',
                'email': 'roberto.sanchez@example.com',
                'telefono': '+507 6000-9012',
                'tipo_persona': 'NATURAL',
                'banco': bancos[2]
            },
            {
                'nombre_completo': 'Empresa Constructora ABC S.A.',
                'fecha_nacimiento': date(2010, 1, 1),
                'nacionalidad': 'Panameña',
                'direccion': 'Calle 50, Edificio Corporativo',
                'email': 'info@constructoraabc.com',
                'telefono': '+507 300-4567',
                'tipo_persona': 'JURIDICO',
                'banco': bancos[3]
            },
            {
                'nombre_completo': 'Ana Patricia Rodríguez Vega',
                'fecha_nacimiento': date(1988, 5, 30),
                'nacionalidad': 'Panameña',
                'direccion': 'Costa del Este, Residencial Oceania',
                'email': 'ana.rodriguez@example.com',
                'telefono': '+507 6000-3456',
                'tipo_persona': 'NATURAL',
                'banco': bancos[0]
            },
        ]
        
        clientes = []
        for data in clientes_data:
            cliente, created = Cliente.objects.get_or_create(
                email=data['email'],
                defaults=data
            )
            clientes.append(cliente)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created cliente: {cliente.nombre_completo}'))
        
        # Create Créditos
        creditos_data = [
            {
                'cliente': clientes[0],
                'descripcion': 'Crédito automotriz para Toyota Corolla 2024',
                'pago_minimo': Decimal('450.00'),
                'pago_maximo': Decimal('650.00'),
                'plazo_meses': 60,
                'banco': bancos[0],
                'tipo_credito': 'AUTOMOTRIZ'
            },
            {
                'cliente': clientes[1],
                'descripcion': 'Crédito hipotecario para apartamento en Costa del Este',
                'pago_minimo': Decimal('1200.00'),
                'pago_maximo': Decimal('1800.00'),
                'plazo_meses': 240,
                'banco': bancos[1],
                'tipo_credito': 'HIPOTECARIO'
            },
            {
                'cliente': clientes[2],
                'descripcion': 'Crédito automotriz para Honda CRV 2023',
                'pago_minimo': Decimal('550.00'),
                'pago_maximo': Decimal('750.00'),
                'plazo_meses': 48,
                'banco': bancos[2],
                'tipo_credito': 'AUTOMOTRIZ'
            },
            {
                'cliente': clientes[3],
                'descripcion': 'Crédito comercial para expansión de negocio',
                'pago_minimo': Decimal('2500.00'),
                'pago_maximo': Decimal('3500.00'),
                'plazo_meses': 36,
                'banco': bancos[3],
                'tipo_credito': 'COMERCIAL'
            },
            {
                'cliente': clientes[4],
                'descripcion': 'Crédito hipotecario para casa en Panamá Pacífico',
                'pago_minimo': Decimal('1500.00'),
                'pago_maximo': Decimal('2200.00'),
                'plazo_meses': 300,
                'banco': bancos[0],
                'tipo_credito': 'HIPOTECARIO'
            },
            {
                'cliente': clientes[0],
                'descripcion': 'Crédito comercial para emprendimiento',
                'pago_minimo': Decimal('800.00'),
                'pago_maximo': Decimal('1200.00'),
                'plazo_meses': 24,
                'banco': bancos[1],
                'tipo_credito': 'COMERCIAL'
            },
        ]
        
        for data in creditos_data:
            credito, created = Credito.objects.get_or_create(
                cliente=data['cliente'],
                descripcion=data['descripcion'],
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created credito: {credito.descripcion[:50]}...'))
        
        self.stdout.write(self.style.SUCCESS('\nDatabase populated successfully!'))
        self.stdout.write(f'Total Bancos: {Banco.objects.count()}')
        self.stdout.write(f'Total Clientes: {Cliente.objects.count()}')
        self.stdout.write(f'Total Créditos: {Credito.objects.count()}')

