from django.shortcuts import render, redirect,  get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import CadastroForm, VeiculoForm, ManutencaoForm
from .models import Veiculo, Manutencao

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CadastroForm()

    return render(request, 'cadastro.html', {'form': form})


def login_view(request):
    erro = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            erro = 'Usuário ou senha inválidos'

    return render(request, 'registration/login.html', {'erro': erro})

@login_required
def home(request):
    total_veiculos = Veiculo.objects.filter(
        proprietario=request.user
    ).count()

    total_manutencoes = Manutencao.objects.filter(
        veiculo__proprietario=request.user
    ).count()

    context = {
        'total_veiculos': total_veiculos,
        'total_manutencoes': total_manutencoes,
    }

    return render(request, 'home.html', context)

@login_required
def cadastrar_veiculo(request):
    if request.method == 'POST':
        form = VeiculoForm(request.POST)
        if form.is_valid():
            veiculo = form.save(commit=False)
            veiculo.proprietario = request.user
            veiculo.save()
            return redirect('lista_veiculos')
    else:
        form = VeiculoForm()

    return render(request, 'veiculos/form.html', {
        'form': form,
        'titulo': 'Cadastrar Veículo',
        'botao': 'Salvar veículo'
    })



@login_required
def lista_veiculos(request):
    veiculos = Veiculo.objects.filter(proprietario=request.user)
    return render(request, 'veiculos/lista.html', {'veiculos': veiculos})

@login_required
def editar_veiculo(request, id):
    veiculo = get_object_or_404(
        Veiculo,
        id=id,
        proprietario=request.user
    )

    if request.method == 'POST':
        form = VeiculoForm(request.POST, instance=veiculo)
        if form.is_valid():
            form.save()
            return redirect('lista_veiculos')
    else:
        form = VeiculoForm(instance=veiculo)

    return render(request, 'veiculos/form.html', {
        'form': form,
        'titulo': 'Editar Veículo',
        'botao': 'Salvar alterações'
    })

@login_required
def excluir_veiculo(request, id):
    veiculo = get_object_or_404(
        Veiculo,
        id=id,
        proprietario=request.user
    )

    if request.method == 'POST':
        veiculo.delete()
        return redirect('lista_veiculos')

    return render(request, 'veiculos/excluir.html', {'veiculo': veiculo})

@login_required
def cadastrar_manutencao(request):
    if request.method == 'POST':
        form = ManutencaoForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            return redirect('lista_manutencoes')
    else:
        form = ManutencaoForm(user=request.user)

    return render(request, 'manutencoes/form.html', {
        'form': form,
        'titulo': 'Cadastrar Manutenção',
        'botao': 'Salvar manutenção'
    })

@login_required
def lista_manutencoes(request):
    manutencoes = Manutencao.objects.filter(
        veiculo__proprietario=request.user
    )
    return render(request, 'manutencoes/lista.html', {'manutencoes': manutencoes})
@login_required
def editar_manutencao(request, id):
    manutencao = get_object_or_404(
        Manutencao,
        id=id,
        veiculo__proprietario=request.user
    )

    if request.method == 'POST':
        form = ManutencaoForm(
            request.POST,
            instance=manutencao,
            user=request.user
        )
        if form.is_valid():
            form.save()
            return redirect('lista_manutencoes')
    else:
        form = ManutencaoForm(
            instance=manutencao,
            user=request.user
        )

    return render(request, 'manutencoes/form.html', {
        'form': form,
        'titulo': 'Editar Manutenção',
        'botao': 'Salvar alterações'
    })


@login_required
def excluir_manutencao(request, id):
    manutencao = get_object_or_404(
        Manutencao,
        id=id,
        veiculo__proprietario=request.user
    )

    if request.method == 'POST':
        manutencao.delete()
        return redirect('lista_manutencoes')

    return render(request, 'manutencoes/excluir.html', {
        'manutencao': manutencao
    })

@login_required
def detalhe_manutencao(request, id):
    manutencao = get_object_or_404(
        Manutencao,
        id=id,
        veiculo__proprietario=request.user
    )

    return render(request, 'manutencoes/detalhe.html', {
        'manutencao': manutencao
    })
