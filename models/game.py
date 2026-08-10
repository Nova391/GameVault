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
    