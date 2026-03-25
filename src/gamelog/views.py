from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserGameList
from . import rawg


def homepage(request):
    search = request.GET.get('search', '')
    genre = request.GET.get('genre', '')
    ordering = request.GET.get('ordering', '-rating')
    page = int(request.GET.get('page', 1))

    games_data = rawg.get_games(page=page, search=search, genre=genre, ordering=ordering)
    genres_data = rawg.get_genres()

    games = games_data.get('results', []) if games_data else []
    if games:
        print(f"First game: {games[0].get('id')} - {games[0].get('name')}")
    genres = genres_data.get('results', []) if genres_data else []
    total_pages = -(-games_data['count'] // 20) if games_data else 1

    context = {
        'games': games,
        'genres': genres,
        'current_page': page,
        'total_pages': total_pages,
        'search': search,
        'selected_genre': genre,
        'ordering': ordering,
    }

    return render(request, 'gamelog/homepage.html', context)


def game_detail(request, game_id):
    # renders the game detail page with user's current status if logged in
    game = rawg.get_game_detail(game_id)

    if not game:
        return redirect('homepage')

    user_game = None
    if request.user.is_authenticated:
        user_game = UserGameList.objects.filter(
            user=request.user,
            rawg_id=game_id
        ).first()

    context = {
        'game': game,
        'user_game': user_game,
        'status_choices': UserGameList.STATUS_CHOICES,
    }

    return render(request, 'gamelog/game_detail.html', context)


@login_required
def add_to_list(request, game_id):
    # adds a game to the user's list with a chosen status
    if request.method == 'POST':
        status = request.POST.get('status')
        game = rawg.get_game_detail(game_id)

        if not game:
            messages.error(request, 'Game not found.')
            return redirect('homepage')

        obj, created = UserGameList.objects.update_or_create(
            user=request.user,
            rawg_id=game_id,
            defaults={
                'game_title': game['name'],
                'cover_image': game.get('background_image', ''),
                'status': status,
            }
        )

        if created:
            messages.success(request, f'"{game["name"]}" added to your list.')
        else:
            messages.success(request, f'"{game["name"]}" status updated to {status}.')

    return redirect('game_detail', game_id=game_id)


@login_required
def remove_from_list(request, game_id):
    # removes a game from the user's list
    if request.method == 'POST':
        game = get_object_or_404(UserGameList, user=request.user, rawg_id=game_id)
        game_title = game.game_title
        game.delete()
        messages.success(request, f'"{game_title}" removed from your list.')

    return redirect('game_detail', game_id=game_id)


@login_required
def update_status(request, game_id):
    # updates the status of a game already in the user's list
    if request.method == 'POST':
        status = request.POST.get('status')
        game = get_object_or_404(UserGameList, user=request.user, rawg_id=game_id)
        game.status = status
        game.save()
        messages.success(request, f'Status updated to {status}.')

    return redirect('game_detail', game_id=game_id)