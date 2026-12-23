from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def index(request):
    if request.user.is_authenticated:
        return redirect('home')

    username = ''
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('home')

        return render(request, 'index.html', {
            'error': 'Nome de usuário ou senha inválidos.',
            'username': username,
        })

    return render(request, 'index.html', {'username': username})


def novo_usuario(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip().title()
        last_name = request.POST.get('last_name', '').strip().title()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        form_data = {
            'first_name': first_name,
            'last_name': last_name,
            'username': username,
            'email': email,
        }

        if not all([first_name, last_name, username, email, password, confirm_password]):
            return render(request, 'novo_usuario.html', {
                'error': 'Preencha todos os campos obrigatórios.',
                'form_data': form_data,
            })

        if len(password) < 6:
            return render(request, 'novo_usuario.html', {
                'error': 'A senha deve ter pelo menos 6 caracteres.',
                'form_data': form_data,
            })

        if password != confirm_password:
            return render(request, 'novo_usuario.html', {
                'error': 'As senhas não coincidem.',
                'form_data': form_data,
            })

        if User.objects.filter(username__iexact=username).exists():
            return render(request, 'novo_usuario.html', {
                'error': 'Este nome de usuário já está cadastrado.',
                'form_data': form_data,
            })

        if User.objects.filter(email__iexact=email).exists():
            return render(request, 'novo_usuario.html', {
                'error': 'Este e-mail já está em uso.',
                'form_data': form_data,
            })

        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password,
        )
        messages.success(request, 'Conta criada com sucesso! Faça login para começar.')
        return redirect('index')

    return render(request, 'novo_usuario.html', {'form_data': {}})


def novo_usuario_sucesso(request):
    return render(request, 'novo_usuario_sucesso.html')


def logout(request):
    auth_logout(request)
    messages.info(request, 'Você saiu da sua conta com segurança.')
    return redirect('index')