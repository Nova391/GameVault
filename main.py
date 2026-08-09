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
    print("5. Exit")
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
            found = False
            for game in games:
                if game.name == thechoosenone:
                    game.show_details()
                    found = True
            if not found:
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
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")
    except:
        print("Invalid input. Please enter a number.")