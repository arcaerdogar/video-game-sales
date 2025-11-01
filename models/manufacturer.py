class Manufacturer:
    def __init__(self, manufacturer_id, headquarters_region_id, manufacturer_name, founded_year=None, num_employees=None):
        self.manufacturer_id = manufacturer_id                          # PK
        self.headquarters_region_id = headquarters_region_id            # FK -> regions.region_id
        self.manufacturer_name = manufacturer_name
        self.founded_year = founded_year
        self.num_employees = num_employees

    def __repr__(self):
        return f"<Manufacturer {self.manufacturer_name}>"
