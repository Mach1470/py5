class Superhero:
    """
    A base class representing a superhero.
    """
    def __init__(self, name, power, weakness):
        """
        Initializes a new Superhero object with a name, power, and weakness.
        This is the constructor.
        """
        self.name = name
        self.power = power
        self.weakness = weakness
        self.is_active = True

    def display_info(self):
        """
        Prints the superhero's key information.
        """
        print(f"--- Hero Info ---")
        print(f"Name: {self.name}")
        print(f"Power: {self.power}")
        print(f"Weakness: {self.weakness}")
        print(f"Status: {'Active' if self.is_active else 'Retired'}\n")

    def use_power(self):
        """
        A generic method for a superhero to use their power.
        """
        print(f"{self.name} uses their incredible power: {self.power}!")

class FlyingSuperhero(Superhero):
    """
    A subclass representing a superhero with the ability to fly.
    This class inherits from the Superhero class.
    """
    def __init__(self, name, power, weakness, flight_speed):
        """
        Initializes a FlyingSuperhero object, calling the parent's
        constructor and adding a new attribute.
        """
        super().__init__(name, power, weakness)
        self.flight_speed = flight_speed

    def fly(self):
        """
        A unique method for a flying superhero.
        """
        print(f"{self.name} is soaring through the sky at {self.flight_speed} mph!")

    # This method overrides the parent's use_power() method
    def use_power(self):
        """
        Overrides the use_power method to show a more specific action.
        This is an example of polymorphism.
        """
        print(f"{self.name} takes to the air, using flight as their main power!")

# --- Main Program ---
if __name__ == "__main__":
    # Create an object from the base class
    superman = Superhero("Superman", "Flight, Super Strength", "Kryptonite")
    superman.display_info()
    superman.use_power()

    print("\n" + "="*30 + "\n")

    # Create an object from the subclass
    iron_man = FlyingSuperhero("Iron Man", "Advanced Suit", "Losing all his friends", 400)
    iron_man.display_info()
    iron_man.fly()
    iron_man.use_power()