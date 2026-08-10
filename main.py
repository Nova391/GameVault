import difflib
import json
class Game:
    def __init__(self, name, genre, platform, rating, completed):
        self.name = name
        self.genre = genre
        self.platform = platform
        self.rating = rating
        self.completed = completed
    def show_details(self):
        print(self.name)
        print("Genre: ", self.genre)
        print("Platform: ", self.platform)
        print("Rating: ", self.rating)
        print("Completed: ", self.completed)
    def to_dict(self):
        return {"name" : self.name, "genre" : self.genre, "platform" : self.platform, "rating" : self.rating, "completed" : self.completed}
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["genre"], data["platform"], data["rating"], data["completed"])
    
game_data = []

with open("games.json", "r") as file:
    data = json.load(file)

games = []

for game_data in data:
    game = Game.from_dict(game_data)
    games.append(game)

def add_game():
    name = input("Game name: ")
    genre = input("Genre: ")
    platform = input("Platform: ")
    rating = float(input("Rating: "))
    completed = input("Completed? (yes/no): ").lower() == "yes"

    game = Game(name, genre, platform, rating, completed)
    games.append(game)

def save_games():
    game_data = []

    for game in games:
        game_data.append(game.to_dict())

    with open("games.json", "w") as file:
        json.dump(game_data, file, indent=4)

while True:
    print("--- GameVault ---")
    print("1. Add Game")
    print("2. Show Games")
    print("3. Search Game")
    print("4. Delete Game")
    print("5. Edit Game")
    print("6. Exit")
    try:
        choice = int(input("Choose an option: "))
        if choice == 1:
            add_game()
            save_games()
        elif choice == 2:
            for game in games:
                game.show_details()
        elif choice == 3:
            thechoosenone = input("Search for a game: ")
            match = []
            found = False
            for game in games:
                if thechoosenone.lower() in game.name.lower():
                    match.append(game)
                    found = True
            if len(match) == 1:
                match[0].show_details()
            elif len(match) >= 2:
                print("Multiple games found: ")
                for number, game in enumerate(match, start=1):
                    print(number, game.name)
                choice = int(input("Choose a game: "))
                match[choice - 1].show_details()
            if not found:
                game_names = [game.name for game in games]
                matches = difflib.get_close_matches(thechoosenone, game_names, n=1, cutoff=0.6)
                if matches:
                    suggested_game = matches[0]
                    print(f'Did you mean "{suggested_game}"?')
                    confirm = input("Show this game? (yes/no): ").lower()
                    if confirm == "yes":
                        for game in games:
                            if game.name == suggested_game:
                                game.show_details()
                    else:
                        print("Search cancelled.")
                else:
                    print("Game not found.")
        elif choice == 4:
            delete_game = input("Game to delete: ")
            found = False
            for game in games:
                if game.name == delete_game:
                    confirm_delete = input(f"Are you sure you want to delete {game.name}? (yes/no): ").lower()
                    found = True
                    if confirm_delete == "yes":
                        games.remove(game)
                        save_games()
                        print("Game deleted successfully.")
                    else:
                        print("Game deletion cancelled.")
            if not found:
                print("Game not found.")
        elif choice == 5:
            game_edit = input("Game to edit: ")
            found = False
            for game in games:
                if game.name == game_edit:
                    print(f"--- Edit {game.name} ---")
                    print("1. Genre")
                    print("2. Platform")
                    print("3. Rating")
                    print("4. Completed")
                    print("5. Cancel")
                    details_edit = int(input("What do you want to edit: "))
                    if details_edit == 1:
                        new_genre = input("New genre: ")
                        game.genre = new_genre
                        print("Game updated successfully.")
                        save_games()
                    elif details_edit == 2:
                        new_platform = input("New platform: ")
                        game.platform = new_platform
                        print("Game updated successfully.")
                        save_games()
                    elif details_edit == 3:
                        try:
                            new_rating = float(input("New rating: "))
                            game.rating = new_rating
                            print("Game updated successfully.")
                            save_games()
                        except ValueError:
                            print("Enter a valid number.")
                    elif details_edit == 4:
                        new_completed = input("Is the game completed? (yes/no):").lower() == "yes"
                        game.completed = new_completed
                        print("Game updated successfully.")
                        save_games()
                    elif details_edit == 5:
                        print("Edit cancelled.")
                        break

        elif choice == 6:
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")
    except:
        print("Invalid input. Please enter a number.")