# Base Class 
#an example of Inheritance + Encapsulation + Polymorphism
class Character:
    def __init__(self, name, power_level):
        self.name = name
        self._power_level = power_level   # encapsulated attribute

    def introduce(self):
        print(f"Hi, I am {self.name} with power level {self._power_level}.")

    # Getter
    def get_power_level(self):
        return self._power_level
    
    # Setter
    def set_power_level(self, new_level):
        if new_level >= 0:
            self._power_level = new_level
        else:
            print("Power level cannot be negative!")

# Derived Class 1
class Superhero(Character):
    def __init__(self, name, power_level, hero_name, ability):
        super().__init__(name, power_level)
        self.hero_name = hero_name
        self.ability = ability

    def use_ability(self):
        print(f"{self.hero_name} uses {self.ability}! 💥")

# Derived Class 2
class Supervillain(Character):
    def __init__(self, name, power_level, villain_name, evil_plan):
        super().__init__(name, power_level)
        self.villain_name = villain_name
        self.evil_plan = evil_plan

    def execute_plan(self):
        print(f"{self.villain_name} is executing plan: {self.evil_plan}! 😈")

# Creating objects
hero = Superhero("Peter", 90, "Spider-Man", "Web Shooting")
villain = Supervillain("Norman", 95, "Green Goblin", "City Chaos")

hero.introduce()
hero.use_ability()

villain.introduce()
villain.execute_plan()



#example of Polymorphism Challenge

class Vehicle:
    def move(self):
        pass  # placeholder for polymorphism

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")

# Test polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # each behaves differently!






