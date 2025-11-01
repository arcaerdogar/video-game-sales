class Games:
    def __init__(self,game_id,platform_id,publisher_id,title,genre,release_year):
        self.game_id = game_id
        self.platform_id = platform_id
        self.publisher_id = publisher_id
        self.title = title
        self.genre = genre
        self.release_year = release_year

#This is where we will define our Games model and its interactions with the database.