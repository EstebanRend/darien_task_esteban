from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from datetime import date, timedelta
from decimal import Decimal
from .models import Banco, Cliente, Credito


class BancoModelTest(TestCase):
    
    def setUp(self):
        self.banco = Banco.objects.create(
            nombre="Banco Nacional",
            tipo="GOBIERNO",
            direccion="Calle Principal 123"
        )
    
    def test_banco_creation(self):
        self.assertEqual(self.banco.nombre, "Banco Nacional")
        self.assertEqual(self.banco.tipo, "GOBIERNO")
        self.assertTrue(isinstance(self.banco, Banco))
    
    def test_banco_str(self):
        expected = "Banco Nacional (Gobierno)"
        self.assertEqual(str(self.banco), expected)


class ClienteModelTest(TestCase):
    
    def setUp(self):
        self.banco = Banco.objects.create(
            nombre="Banco Test",
            tipo="PRIVADO"
        )
        self.cliente = Cliente.objects.create(
            nombre_completo="Juan Pérez",
            fecha_nacimiento=date(1990, 5, 15),
            nacionalidad="Panameña",
            email="juan@example.com",
            tipo_persona="NATURAL",
            banco=self.banco
        )
    
    def test_cliente_creation(self):
        self.assertEqual(self.cliente.nombre_completo, "Juan Pérez")
        self.assertEqual(self.cliente.email, "juan@example.com")
        self.assertTrue(isinstance(self.cliente, Cliente))
    
    def test_cliente_age_calculation(self):
        expected_age = date.today().year - 1990
        if (date.today().month, date.today().day) < (5, 15):
            expected_age -= 1
        self.assertEqual(self.cliente.edad, expected_age)
    
    def test_cliente_str(self):
        self.assertEqual(str(self.cliente), "Juan Pérez")


class CreditoModelTest(TestCase):
    
    def setUp(self):
        self.banco = Banco.objects.create(
            nombre="Banco Test",
            tipo="PRIVADO"
        )
        self.cliente = Cliente.objects.create(
            nombre_completo="María López",
            fecha_nacimiento=date(1985, 3, 20),
            email="maria@example.com",
            tipo_persona="NATURAL",
            banco=self.banco
        )
        self.credito = Credito.objects.create(
            cliente=self.cliente,
            descripcion="Crédito Automotriz",
            pago_minimo=Decimal("500.00"),
            pago_maximo=Decimal("800.00"),
            plazo_meses=36,
            banco=self.banco,
            tipo_credito="AUTOMOTRIZ"
        )
    
    def test_credito_creation(self):
        self.assertEqual(self.credito.descripcion, "Crédito Automotriz")
        self.assertEqual(self.credito.pago_minimo, Decimal("500.00"))
        self.assertTrue(isinstance(self.credito, Credito))
    
    def test_credito_monto_total_estimado(self):
        expected = Decimal("800.00") * 36
        self.assertEqual(self.credito.monto_total_estimado, expected)
    
    def test_credito_validation(self):
        from django.core.exceptions import ValidationError
        
        credito = Credito(
            cliente=self.cliente,
            descripcion="Test",
            pago_minimo=Decimal("1000.00"),
            pago_maximo=Decimal("500.00"),
            plazo_meses=12,
            banco=self.banco,
            tipo_credito="COMERCIAL"
        )
        
        with self.assertRaises(ValidationError):
            credito.save()


class BancoAPITest(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.banco = Banco.objects.create(
            nombre="Banco API Test",
            tipo="PRIVADO",
            direccion="Dirección Test"
        )
        self.list_url = reverse('core:banco-list')
        self.detail_url = reverse('core:banco-detail', args=[self.banco.id])
        
        self.client.force_authenticate(user=self.user)
    
    def test_get_banco_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_get_banco_detail(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['nombre'], "Banco API Test")
    
    def test_create_banco(self):
        data = {
            'nombre': 'Nuevo Banco',
            'tipo': 'GOBIERNO',
            'direccion': 'Nueva Dirección'
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Banco.objects.count(), 2)


class ClienteAPITest(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.banco = Banco.objects.create(
            nombre="Banco Test",
            tipo="PRIVADO"
        )
        self.cliente = Cliente.objects.create(
            nombre_completo="Test Cliente",
            fecha_nacimiento=date(1990, 1, 1),
            email="test@example.com",
            tipo_persona="NATURAL",
            banco=self.banco
        )
        self.list_url = reverse('core:cliente-list')
        self.detail_url = reverse('core:cliente-detail', args=[self.cliente.id])
        
        self.client.force_authenticate(user=self.user)
    
    def test_get_cliente_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_create_cliente(self):
        data = {
            'nombre_completo': 'Nuevo Cliente',
            'fecha_nacimiento': '1995-06-15',
            'email': 'nuevo@example.com',
            'tipo_persona': 'NATURAL',
            'banco': self.banco.id
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Cliente.objects.count(), 2)


class CreditoAPITest(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.banco = Banco.objects.create(
            nombre="Banco Test",
            tipo="PRIVADO"
        )
        self.cliente = Cliente.objects.create(
            nombre_completo="Test Cliente",
            fecha_nacimiento=date(1990, 1, 1),
            email="test@example.com",
            tipo_persona="NATURAL",
            banco=self.banco
        )
        self.credito = Credito.objects.create(
            cliente=self.cliente,
            descripcion="Test Crédito",
            pago_minimo=Decimal("300.00"),
            pago_maximo=Decimal("500.00"),
            plazo_meses=24,
            banco=self.banco,
            tipo_credito="COMERCIAL"
        )
        self.list_url = reverse('core:credito-list')
        self.detail_url = reverse('core:credito-detail', args=[self.credito.id])
        
        self.client.force_authenticate(user=self.user)
    
    def test_get_credito_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_create_credito(self):
        data = {
            'cliente': self.cliente.id,
            'descripcion': 'Nuevo Crédito',
            'pago_minimo': '400.00',
            'pago_maximo': '600.00',
            'plazo_meses': 12,
            'banco': self.banco.id,
            'tipo_credito': 'HIPOTECARIO'
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Credito.objects.count(), 2)
    
    def test_credito_validation_pago_minimo_greater_than_maximo(self):
        data = {
            'cliente': self.cliente.id,
            'descripcion': 'Invalid Crédito',
            'pago_minimo': '700.00',
            'pago_maximo': '500.00',
            'plazo_meses': 12,
            'banco': self.banco.id,
            'tipo_credito': 'COMERCIAL'
        }
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
