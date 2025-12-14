class Platform:
    def __init__(self, platform_id, manufacturer_id, platform_name, release_year=None, generation=None, manufacturer_name=None):
        self.platform_id = platform_id
        self.manufacturer_id = manufacturer_id
        self.platform_name = platform_name
        self.release_year = release_year
        self.generation = generation
        self.manufacturer_name = manufacturer_name

    def __repr__(self):
        return f"<Platform {self.platform_name}>"
