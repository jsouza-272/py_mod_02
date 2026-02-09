class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant():
    def __init__(self, name: str, water: int, sun: int) -> None:
        self.name = name
        self.water = water
        self.sunlight = sun


class GardenManagement():
    def __init__(self) -> None:
        self.plants = []
        self.water_tank = 2

    def add_plant(self, plant: Plant) -> None:
        try:
            if plant.name == "":
                raise PlantError("Error adding plant: "
                                 + "Plant name cannot be empty!")
            else:
                self.plants.append(plant)
                print(f"Added {plant.name} successfully")
        except PlantError as error:
            print(error)

    def check_plant_health(self) -> None:
        try:
            for p in self.plants:
                if p.water > 10:
                    raise PlantError(f"Error checking {p.name}: Water level"
                                     + f" {p.water} is too high (max 10)")
                elif p.water < 1:
                    raise PlantError(f"Error: The {p.name} is dehydrating "
                                     + "and not loving it. (min 1)")
                elif p.sunlight > 12:
                    raise PlantError(f"Error checking {p.name}: Sunlight hours"
                                     + f"{p.sunlight} is too high (max 12)")
                elif p.sunlight > 12:
                    raise PlantError(f"Error checking {p.name}: Sunlight hours"
                                     + f"{p.sunlight} is too low (min 2)")
                else:
                    print(f"{p.name}: healthy (water: {p.water}, sun: "
                          + f"{p.sunlight})")
        except PlantError as error:
            print(error)

    def get_some_sun(self) -> None:
        try:
            for p in self.plants:
                if p.sunlight >= 11:
                    raise PlantError(f"Error: Sun denied for {p.name}:"
                                     + " excessive tan levels.")
                else:
                    p.sunlight += 2
                    print(f"{p.name} got a tan successfully.")
        except PlantError as error:
            print(error)

    def watering(self) -> None:
        print("Opening watering system")
        try:
            for p in self.plants:
                if self.water_tank == 0:
                    raise WaterError("Error: We are out of water in the tank.")
                p.water += 1
                self.water_tank -= 1
                print(f"The {p.name} was hydrated successfully.")
        except WaterError as error:
            print(error)
            self.recovery()
        finally:
            print("Closing watering system (cleanup)")

    def recovery(self) -> None:
        try:
            if self.water_tank == 0:
                raise WaterError("Error: The water tank is empty. "
                                 + "No more water!")
        except WaterError as error:
            print(error)
            print("Activating garden recovery system.")
            print("Garden recovery system online.")
            p = 0
            while self.water_tank < 50:
                self.water_tank += 25
                if self.water_tank > 0:
                    p = (self.water_tank / 50) * 100
                print(f"Filling the water tank: {p:.0f}%")
            print("Water tank reached maximum capacity.")
            print("Shutting down garden recovery system.")
            print("Garden recovery system offline.")


def test_garden_management() -> None:
    print("=== Garden Management System ===")
    plants = [Plant("tomato", 4, 8),
              Plant("lettuce", 14, 5),
              Plant("", 5, 5)]
    g = GardenManagement()
    print("\nAdding plants to garden...")
    for p in plants:
        g.add_plant(p)
    print("\nWatering plants...")
    g.watering()
    print("\nChecking plant health...")
    g.check_plant_health()
    print("\nChecking plant health...")
    g.recovery()
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
