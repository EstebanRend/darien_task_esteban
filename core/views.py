from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Banco, Cliente, Credito
from .forms import BancoForm, ClienteForm, CreditoForm


def index(request):
    context = {
        'total_bancos': Banco.objects.count(),
        'total_clientes': Cliente.objects.count(),
        'total_creditos': Credito.objects.count(),
    }
    return render(request, 'core/index.html', context)


# Banco views
def banco_list(request):
    bancos = Banco.objects.all()
    return render(request, 'core/banco_list.html', {'bancos': bancos})


def banco_create(request):
    if request.method == 'POST':
        form = BancoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Banco creado exitosamente.')
            return redirect('core:banco_list')
    else:
        form = BancoForm()
    
    return render(request, 'core/banco_form.html', {'form': form, 'action': 'Crear'})


def banco_edit(request, pk):
    banco = get_object_or_404(Banco, pk=pk)
    
    if request.method == 'POST':
        form = BancoForm(request.POST, instance=banco)
        if form.is_valid():
            form.save()
            messages.success(request, 'Banco actualizado exitosamente.')
            return redirect('core:banco_list')
    else:
        form = BancoForm(instance=banco)
    
    return render(request, 'core/banco_form.html', {
        'form': form,
        'action': 'Editar',
        'banco': banco
    })


@require_http_methods(["DELETE", "POST"])
def banco_delete(request, pk):
    banco = get_object_or_404(Banco, pk=pk)
    
    try:
        banco_nombre = banco.nombre
        banco.delete()
        return JsonResponse({
            'success': True,
            'message': f'Banco "{banco_nombre}" eliminado exitosamente.'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error al eliminar el banco: {str(e)}'
        }, status=400)


# Cliente views
def cliente_list(request):
    clientes = Cliente.objects.select_related('banco').all()
    return render(request, 'core/cliente_list.html', {'clientes': clientes})


def cliente_create(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente creado exitosamente.')
            return redirect('core:cliente_list')
    else:
        form = ClienteForm()
    
    return render(request, 'core/cliente_form.html', {'form': form, 'action': 'Crear'})


def cliente_edit(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente actualizado exitosamente.')
            return redirect('core:cliente_list')
    else:
        form = ClienteForm(instance=cliente)
    
    return render(request, 'core/cliente_form.html', {
        'form': form,
        'action': 'Editar',
        'cliente': cliente
    })


@require_http_methods(["DELETE", "POST"])
def cliente_delete(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    
    try:
        cliente_nombre = cliente.nombre_completo
        cliente.delete()
        return JsonResponse({
            'success': True,
            'message': f'Cliente "{cliente_nombre}" eliminado exitosamente.'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error al eliminar el cliente: {str(e)}'
        }, status=400)


# Credito views
def credito_list(request):
    creditos = Credito.objects.select_related('cliente', 'banco').all()
    return render(request, 'core/credito_list.html', {'creditos': creditos})


def credito_create(request):
    if request.method == 'POST':
        form = CreditoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Crédito creado exitosamente.')
            return redirect('core:credito_list')
    else:
        form = CreditoForm()
    
    return render(request, 'core/credito_form.html', {'form': form, 'action': 'Crear'})


def credito_edit(request, pk):
    credito = get_object_or_404(Credito, pk=pk)
    
    if request.method == 'POST':
        form = CreditoForm(request.POST, instance=credito)
        if form.is_valid():
            form.save()
            messages.success(request, 'Crédito actualizado exitosamente.')
            return redirect('core:credito_list')
    else:
        form = CreditoForm(instance=credito)
    
    return render(request, 'core/credito_form.html', {
        'form': form,
        'action': 'Editar',
        'credito': credito
    })


@require_http_methods(["DELETE", "POST"])
def credito_delete(request, pk):
    credito = get_object_or_404(Credito, pk=pk)
    
    try:
        credito_desc = credito.descripcion
        credito.delete()
        return JsonResponse({
            'success': True,
            'message': f'Crédito "{credito_desc}" eliminado exitosamente.'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error al eliminar el crédito: {str(e)}'
        }, status=400)
