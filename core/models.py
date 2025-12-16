from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, EmailValidator
from django.core.exceptions import ValidationError
from datetime import date


class Banco(models.Model):
    TIPO_CHOICES = [
        ('PRIVADO', 'Privado'),
        ('GOBIERNO', 'Gobierno'),
    ]
    
    nombre = models.CharField(max_length=200, unique=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    direccion = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Banco'
        verbose_name_plural = 'Bancos'
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_display()})"


class Cliente(models.Model):
    TIPO_PERSONA_CHOICES = [
        ('NATURAL', 'Natural'),
        ('JURIDICO', 'Jurídico'),
    ]
    
    nombre_completo = models.CharField(max_length=255)
    fecha_nacimiento = models.DateField()
    edad = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(99)],
        editable=False
    )
    nacionalidad = models.CharField(max_length=100, blank=True)
    direccion = models.TextField(blank=True)
    email = models.EmailField(validators=[EmailValidator()])
    telefono = models.CharField(max_length=20, blank=True)
    tipo_persona = models.CharField(max_length=20, choices=TIPO_PERSONA_CHOICES)
    banco = models.ForeignKey(
        Banco,
        on_delete=models.PROTECT,
        related_name='clientes'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['nombre_completo']),
        ]
    
    def __str__(self):
        return self.nombre_completo
    
    def clean(self):
        super().clean()
        if self.fecha_nacimiento:
            calculated_age = self._calculate_age(self.fecha_nacimiento)
            if calculated_age < 1 or calculated_age > 99:
                raise ValidationError({
                    'fecha_nacimiento': 'La edad debe estar entre 1 y 99 años.'
                })
    
    def save(self, *args, **kwargs):
        # Auto-calculate age from birth date
        if self.fecha_nacimiento:
            self.edad = self._calculate_age(self.fecha_nacimiento)
        self.full_clean()
        super().save(*args, **kwargs)
    
    @staticmethod
    def _calculate_age(birth_date):
        today = date.today()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age


class Credito(models.Model):
    TIPO_CREDITO_CHOICES = [
        ('AUTOMOTRIZ', 'Automotriz'),
        ('HIPOTECARIO', 'Hipotecario'),
        ('COMERCIAL', 'Comercial'),
    ]
    
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name='creditos'
    )
    descripcion = models.CharField(max_length=500)
    pago_minimo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    pago_maximo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    plazo_meses = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)
    banco = models.ForeignKey(
        Banco,
        on_delete=models.PROTECT,
        related_name='creditos'
    )
    tipo_credito = models.CharField(max_length=20, choices=TIPO_CREDITO_CHOICES)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Crédito'
        verbose_name_plural = 'Créditos'
        ordering = ['-fecha_registro']
        indexes = [
            models.Index(fields=['tipo_credito']),
            models.Index(fields=['fecha_registro']),
        ]
    
    def __str__(self):
        return f"{self.get_tipo_credito_display()} - {self.cliente.nombre_completo}"
    
    def clean(self):
        super().clean()
        if self.pago_minimo and self.pago_maximo:
            if self.pago_minimo > self.pago_maximo:
                raise ValidationError({
                    'pago_minimo': 'El pago mínimo no puede ser mayor que el pago máximo.',
                    'pago_maximo': 'El pago máximo no puede ser menor que el pago mínimo.'
                })
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    @property
    def monto_total_estimado(self):
        return self.pago_maximo * self.plazo_meses
