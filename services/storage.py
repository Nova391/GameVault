import json
from models.game import Game

def load_games():
    with open("games.json", "r") as file:
        data = json.load(file)
        games = []
        for game_data in data:
            game = Game.from_dict(game_data)
            games.append(game)
    return games

def save_games(games):
    game_data = []
    for game in games:
        game_data.append(game.to_dict())
    with open("games.json", "w") as file:
        json.dump(game_data, file, indent=4)
