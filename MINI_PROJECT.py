'''
Project: Vehicle Rental System

Problem Statement
You are building a small program for a vehicle rental company.

 Requirements
Create a base  class Vehicle with attributes:brand model And a method show_details() that prints them.

Create a child class Car that inherits from Vehicle.
Extra attribute: seating_capacity
Method rental_price(days) → calculates rental price as days * 1000.
Override show_details() to display seating capacity too.

Create another child class Bike that inherits from Vehicle.
Extra attribute: engine_cc
Method rental_price(days) → calculates rental price as days * 500.
Override show_details() to display engine CC.

Create objects for both Car and Bike, display their details, and calculate rental price for a given number of days.
'''




class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show_details(self):
        print(f"Brand: {self.brand} | Model: {self.model}")


class Car(Vehicle):

    def __init__(self, brand, model, seating_capacity):
        super().__init__(brand, model)      # gets brand and model from Vehicle
        self.seating_capacity = seating_capacity
        

    def rental_price(self, days):         # days * 1000
        price = days * 1000
        print(f"Car Rental for {days} days: ₹{price}")

    def show_details(self):                 # overrides Vehicle's show_details()
        print("-------Car Details-------")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Seating Capacity: {self.seating_capacity}")


class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)      # gets brand and model from Vehicle
        self.engine_cc = engine_cc

    def rental_price(self, days):           # days * 500
        price = days * 500
        print(f"Bike Rental for {days} days: ₹{price}")

    def show_details(self):                 # overrides Vehicle's show_details()
        print("\n-------Bike Details-------")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Engine CC: {self.engine_cc}")


# ============================================
# Creating Objects
# ============================================

'''
car  = Car("Toyota", "Innova", 7)
bike = Bike("Royal Enfield", "Bullet", 350)


# ============================================
# Displaying Details
# ============================================
car.show_details()
bike.show_details()


# ============================================
# Calculating Rental Prices
# ============================================
print("\n-----Rental Prices-----")
car.rental_price(10)     # 3 days * 1000 = 3000
bike.rental_price(3)    # 3 days * 500  = 1500


'''
car_brands = [

    "Toyota",
    "Honda",
    "Hyundai",
    "Kia",
    "BMW",
    "Mercedes-Benz",
    "Audi",
    "Ford",
    "Tesla",
    "Volkswagen"
]

bike_brands = [
    "Royal Enfield",
    "Honda",
    "Yamaha",
    "Kawasaki",
    "Suzuki",
    "KTM",
    "Bajaj",
    "TVS",
    "Hero",
    "Ducati"
]


car_models = {

    "Toyota": ["Camry", "Corolla", "Fortuner", "Innova Crysta", "Hilux"],

    "Honda": ["City", "Amaze", "Elevate", "Civic", "CR-V"],

    "Hyundai": ["Creta", "Venue", "Verna", "i20", "Alcazar"],

    "Kia": ["Seltos", "Sonet", "Carens", "Carnival", "EV6"],

    "BMW": ["3 Series", "5 Series", "7 Series", "X1", "X5"],

    "Mercedes-Benz": ["C-Class", "E-Class", "S-Class", "GLA", "GLE"],

    "Audi": ["A4", "A6", "Q3", "Q5", "Q7"],

    "Ford": ["Mustang", "Endeavour", "EcoSport", "F-150", "Explorer"],

    "Tesla": ["Model S", "Model 3", "Model X", "Model Y", "Cybertruck"],

    "Volkswagen": ["Polo", "Virtus", "Taigun", "Tiguan", "Passat"]
}

bike_models = {

    "Royal Enfield": ["Classic 350", "Hunter 350", "Bullet 350", "Meteor 350", "Himalayan"],

    "Honda": ["Shine", "SP 125", "Unicorn", "Hornet 2.0", "CB350"],

     "Yamaha": ["R15 V4", "MT-15", "FZ-S FI", "Fascino 125", "Aerox 155"],
    
    "Kawasaki": ["Ninja 300", "Ninja 650", "Z650", "Versys 650", "ZX-10R"],
    
    "Suzuki": ["Gixxer", "Gixxer SF", "V-Strom SX", "Hayabusa", "Access 125"],
    
    "KTM": ["Duke 200", "Duke 390", "RC 200", "RC 390", "Adventure 390"],
    
    "Bajaj": ["Pulsar NS200", "Pulsar N160", "Pulsar RS200", "Dominar 400", "Avenger 220"],
    
    "TVS": ["Apache RTR 160", "Apache RTR 200", "Ronin", "Raider 125", "Jupiter"],
    
    "Hero": ["Splendor Plus", "HF Deluxe", "Xtreme 160R", "Passion Plus", "Karizma XMR"],
    
    "Ducati": ["Panigale V4", "Monster", "Multistrada V4", "Scrambler", "Diavel V4"]

}

def car_rental():
    for i,brand in enumerate(car_brands,1):
     print(f"{i}. {brand}")

    while True:
        enter_brand_num = int(input("select brand num by seeing brand_list: "))
        if 1 <= enter_brand_num <= len(car_brands):
            selected_brand = car_brands[enter_brand_num-1]
            print("You selected: ",selected_brand)
            break

        else:
            print(f"Please  select number between 1 and {len(car_brands)}")
    models = car_models[selected_brand]

    for i ,model in enumerate(models,1):
                print(f"{i}.{model}")

    while True:
        enter_model_num = int(input("select model num: "))
        if 1 <= enter_model_num <= len(models):
            selected_model_num =models[enter_model_num -1]
            print("You selected model: ",selected_model_num)
            break
        else:
             print("invalid model choice")
        

    print("Seating Capacity")
    seating_options =[2,4,5,7,8]
    for i,seats in enumerate(seating_options,1):
            print(f"{i}.{seats}")
    while True:
        seating_capacity = int(input("enter seating capacity number by seeing list : "))
    
        if 1<= seating_capacity <= len(seating_options):
            select_seating_capacity = seating_options[seating_capacity-1]
            print(f"You selected seating capacity: {select_seating_capacity}")
            break

        else:
            print("Invalid seating Choice")


    while True:
        days = int(input("Enter rental days: "))

        if days > 0:
             break

        else:
             print("Days should be greater than 0")    
    car = Car(selected_brand,
              selected_model_num,
              select_seating_capacity)

    car.show_details()
    car.rental_price(days)




# bike

def bike_rental():
    # show bike brands
    for i, bike in enumerate(bike_brands, 1):
        print(f"{i}. {bike}")

    # select brand
    while True:
        select_bike_brand = int(input("enter bike brand num: "))
        if 1 <= select_bike_brand <= len(bike_brands):
            get_bike_brand = bike_brands[select_bike_brand - 1]
            print("You selected:", get_bike_brand)
            break
        else:
            print(f"enter between 1 and {len(bike_brands)}")

    # get models for selected brand
    get_bike_model = bike_models[get_bike_brand]
    for i, bk_model in enumerate(get_bike_model, 1):
        print(f"{i}. {bk_model}")

    # select model
    while True:
        select_bike_model = int(input("enter bike model num: "))
        if 1 <= select_bike_model <= len(get_bike_model):
            select_bk_model = get_bike_model[select_bike_model - 1]
            print("You selected:", select_bk_model)
            break
        else:
            print("select correct model")

    # show engine options
    engine_options = [100, 150, 200, 250, 350, 390, 450, 650, 750, 1000]
    print("Engine CC options")
    for i, engine in enumerate(engine_options, 1):
        print(f"{i}. {engine}")

    # select engine cc
    while True:
        select_cc = int(input("select a num for cc: "))
        if 1 <= select_cc <= len(engine_options):
            get_cc = engine_options[select_cc - 1]
            print(f"You selected {get_cc} engine cc")
            break
        else:
            print("select correct cc")

    # rental days
    while True:
         days = int(input("Enter rental days: "))

         if days > 0:
             break

         else:
             print("Days should be greater than 0")
    # create Bike object
    bike = Bike(get_bike_brand, select_bk_model, get_cc)
    bike.show_details()
    bike.rental_price(days)
    








# ----------------------------------------------
#---------------------------------------------
print("1. Car")
print("2. Bike")

while True:
    try:
        choose =int(input("Enter your choice: "))

        if choose == 1:
         car_rental()
         break

     
        elif choose == 2:
         bike_rental()
         break
        else:
         print("Invalid , choose correct one")
    except ValueError:
        print("please enter digits only")
        

   
