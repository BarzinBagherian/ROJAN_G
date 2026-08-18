from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required

User = get_user_model()


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)

            if user.is_superuser:
                return redirect('admin_page')
            else:
                return redirect('user_page')

        else:
            return render(request, 'Login.html', {'error': 'Invalid username or password'})

    return render(request, 'Login.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        last_name = request.POST.get('lastname')
        birthdate = request.POST.get('birthdate')

        if User.objects.filter(username=username).exists():
            return render(request, 'Login.html', {'error': 'User already exists'})

        User.objects.create_user(
            username=username,
            password=password,
            last_name=last_name,
            birthdate=birthdate
        )

        return redirect('login')

    return redirect('login')


@login_required(login_url='login')
def admin_page(request):
    return render(request, 'admin_user_page.html')


@login_required(login_url='login')
def user_page(request):
    return render(request, 'normal_user_page.html')


def landing(request):
    context = {
        'title': 'Rojan Gallery',
        'user': request.user,
    }
    return render(request, 'landing_page.html', context)

def aboutUs(request) :
        return render(request, "Options/About-us.html")
