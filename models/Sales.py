class Sales:
    def __init__(self, sales_id, game_id, na_sales, eu_sales, jp_sales, other_sales, global_sales):
        self.sales_id = sales_id
        self.game_id = game_id
        self.na_sales = na_sales
        self.eu_sales = eu_sales
        self.jp_sales = jp_sales
        self.other_sales = other_sales
        self.global_sales = global_sales

#This is where we will define our Sales model and its interactions with the database.
