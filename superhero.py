# Base Superhero class
class Superhero:
    def __init__(self, name, power_level, city):
        self._name = name  # Encapsulated attribute
        self._power_level = power_level
        self._city = city
        self._is_active = True
    @property
    def name(self):
        return self._name
    @property
    def power_level(self):
        return self._power_level

    @power_level.setter
    def power_level(self, value):
        if value < 0:
            raise ValueError("Power level cannot be negative")
        self._power_level = value
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

    def use_power(self):
        return f"{self._name} is using their powers in {self._city}!"

    def toggle_active_status(self):
        self._is_active = not self._is_active
        return f"{self._name} is {'active' if self._is_active else 'retired'}."

class FlyingHero(Superhero):
    def __init__(self, name, power_level, city, flight_speed):
        super().__init__(name, power_level, city)
        self.flight_speed = flight_speed

    def move(self):
        return f"{self._name} is flying at {self.flight_speed} mph!"

    def use_power(self):
        return f"{super().use_power()} Soaring through the skies!"
class SpeedsterHero(Superhero):
    def __init__(self, name, power_level, city, run_speed):
        super().__init__(name, power_level, city)
        self.run_speed = run_speed

    def move(self):
        return f"{self._name} is running at {self.run_speed} mph!"

    def use_power(self):
        return f"{super().use_power()} Zooming at incredible speeds!"
class TeleportingHero(Superhero):
    def __init__(self, name, power_level, city, teleport_range):
        super().__init__(name, power_level, city)
        self.teleport_range = teleport_range

    def move(self):
        return f"{self._name} teleports up to {self.teleport_range} miles!"

    def use_power(self):
        return f"{super().use_power()} Instantly teleporting to save the day!"
def main():
    # Create instances of different superheroes
    skyhawk = FlyingHero("Skyhawk", 85, "Metropolis", 500)
    flashbolt = SpeedsterHero("Flashbolt", 90, "Star City", 300)
    blink = TeleportingHero("Blink", 75, "Gotham", 100)

    heroes = [skyhawk, flashbolt, blink]
    print("Superhero Movement Showcase:")
    for hero in heroes:
        print(hero.move())

    print("\nSuperhero Powers in Action:")
    for hero in heroes:
        print(hero.use_power())

    print("\nManaging Superhero Status:")
    print(f"Initial power level for {skyhawk.name}: {skyhawk.power_level}")
    skyhawk.power_level = 95  # Using setter
    print(f"Updated power level for {skyhawk.name}: {skyhawk.power_level}")
    print(skyhawk.toggle_active_status())

if __name__ == "__main__":
    main()