from django import forms
from .models import Banco, Cliente, Credito


class BancoForm(forms.ModelForm):
    
    class Meta:
        model = Banco
        fields = ['nombre', 'tipo', 'direccion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del banco'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-control'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Dirección del banco'
            }),
        }


class ClienteForm(forms.ModelForm):
    
    class Meta:
        model = Cliente
        fields = [
            'nombre_completo',
            'fecha_nacimiento',
            'nacionalidad',
            'direccion',
            'email',
            'telefono',
            'tipo_persona',
            'banco'
        ]
        widgets = {
            'nombre_completo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre completo'
            }),
            'fecha_nacimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'nacionalidad': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nacionalidad'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Dirección'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Teléfono'
            }),
            'tipo_persona': forms.Select(attrs={
                'class': 'form-control'
            }),
            'banco': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


class CreditoForm(forms.ModelForm):
    
    class Meta:
        model = Credito
        fields = [
            'cliente',
            'banco',
            'tipo_credito',
            'descripcion',
            'pago_minimo',
            'pago_maximo',
            'plazo_meses'
        ]
        widgets = {
            'cliente': forms.Select(attrs={
                'class': 'form-control'
            }),
            'banco': forms.Select(attrs={
                'class': 'form-control'
            }),
            'tipo_credito': forms.Select(attrs={
                'class': 'form-control'
            }),
            'descripcion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción del crédito'
            }),
            'pago_minimo': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            }),
            'pago_maximo': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            }),
            'plazo_meses': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Número de meses'
            }),
        }

