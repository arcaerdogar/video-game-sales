class Platform:
    def __init__(self, platform_id, manufacturer_id, platform_name, release_year=None, generation=None):
        self.platform_id = platform_id                  # PK
        self.manufacturer_id = manufacturer_id          # FK -> manufacturers.manufacturer_id
        self.platform_name = platform_name
        self.release_year = release_year
        self.generation = generation

    def __repr__(self):
        return f"<Platform {self.platform_name}>"
