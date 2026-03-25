import requests
from django.conf import settings

BASE_URL = 'https://api.rawg.io/api'


def get_games(page=1, search=None, genre=None, ordering='-rating'):
    params = {
        'key': settings.RAWG_API_KEY,
        'page_size': 20,
        'page': page,
        'ordering': ordering,
    }

    if search:
        params['search'] = search
    if genre:
        params['genres'] = genre

    response = requests.get(f'{BASE_URL}/games', params=params)

    if response.status_code == 200:
        return response.json()
    return None


def get_genres():
    params = {'key': settings.RAWG_API_KEY}
    response = requests.get(f'{BASE_URL}/genres', params=params)

    if response.status_code == 200:
        return response.json()
    return None

def get_game_detail(game_id):
    params = {'key': settings.RAWG_API_KEY}
    response = requests.get(f'{BASE_URL}/games/{game_id}', params=params)

    if response.status_code == 200:
        return response.json()
    return None