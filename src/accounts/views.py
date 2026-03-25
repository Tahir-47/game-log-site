from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from gamelog.models import UserGameList


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('homepage')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to GameLog, {user.username}!')
            return redirect('homepage')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('homepage')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'homepage')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been logged out.')
        return redirect('homepage')
    return redirect('homepage')


@login_required
def profile_view(request):
    # displays user profile and their game list with optional status filter
    status_filter = request.GET.get('status', 'all')

    if status_filter == 'all':
        game_list = UserGameList.objects.filter(user=request.user)
    else:
        game_list = UserGameList.objects.filter(user=request.user, status=status_filter)

    counts = {
        'all': UserGameList.objects.filter(user=request.user).count(),
        'playing': UserGameList.objects.filter(user=request.user, status='playing').count(),
        'completed': UserGameList.objects.filter(user=request.user, status='completed').count(),
        'wishlist': UserGameList.objects.filter(user=request.user, status='wishlist').count(),
    }

    context = {
        'game_list': game_list,
        'status_filter': status_filter,
        'counts': counts,
    }

    return render(request, 'accounts/profile.html', context)