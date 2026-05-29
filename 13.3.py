class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating=0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating
    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
        print(f"Рейтинг:{self.rating}")

    def open_restaurant(self):
        print("Ресторан открыт")
    def update_rating(self , new_rating):
        self.rating = new_rating
        print(f"Новый рейтинг ресторана {self.restaurant_name}: {self.rating}")

newRestaurant = Restaurant("Xinkali" , "Грузинская кухня")
print(newRestaurant.restaurant_name)
print(newRestaurant.cuisine_type)

newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()


newRestaurant.update_rating(5)
newRestaurant.describe_restaurant()