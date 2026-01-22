class GardenError(Exception):
    def __init__(self, message: str = "", plant: str = "") -> None:
        self.plant = plant
        if type(self) is PlantError:
            message += f" The {plant} plant is wilting!"
        elif type(self) is WaterError:
            message += "Not enough water in the tank!"
        elif type(self) is GardenError and plant != "":
            message += f"Caught a garden error: The {plant} plant is wilting!"
        elif type(self) is GardenError and plant == "":
            message += "Caught a garden error: Not enough water in the tank!"
        super().__init__(message)

    def __str__(self):
        return self.args[0]


class PlantError(GardenError):
    def __init__(self, message="Caught PlantError:", plant: str = "") -> None:
        super().__init__(message, plant)

    def __str__(self) -> str:
        return super().__str__()


class WaterError(GardenError):
    def __init__(self, message="Caught WaterError: ") -> None:
        super().__init__(message)

    def __str__(self) -> str:
        return super().__str__()


def test_plant_error():
    print("\nTesting PlantError...")
    try:
        raise PlantError("Caught PlantError:", "tomato")
    except PlantError as e:
        print(e)


def test_water_error():
    print("\nTesting WaterError...")
    try:
        raise WaterError()
    except GardenError as e:
        print(f"{e}")


def test_garden_error1():
    print("\nTesting catching all garden errors...")
    try:
        raise GardenError("", "tomato")
    except GardenError as e:
        print(e)


def test_garden_error2():
    try:
        raise GardenError()
    except GardenError as e:
        print(e)


def main():
    print("=== Custom Garden Errors Demo ===")
    test_plant_error()
    test_water_error()
    test_garden_error1()
    test_garden_error2()
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
