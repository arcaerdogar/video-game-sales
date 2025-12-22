class Games:
    def __init__(self, game_id, platform_id, publisher_id, title, genre, release_year, sales_id=None):
        self.game_id = game_id
        self.platform_id = platform_id
        self.publisher_id = publisher_id
        self.title = title
        self.genre = genre
        self.release_year = release_year
        self.sales_id = sales_id
