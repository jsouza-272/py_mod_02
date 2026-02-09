class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def test_plant_error() -> None:
    print("\nTesting PlantError...")
    try:
        raise PlantError("Caught PlantError: The tomato plant is wilting!")
    except PlantError as e:
        print(e)


def test_water_error() -> None:
    print("\nTesting WaterError...")
    try:
        raise WaterError("Caught WaterError: Not enough water in the tank!")
    except GardenError as e:
        print(f"{e}")


def test_garden_error1() -> None:
    print("\nTesting catching all garden errors...")
    try:
        raise GardenError("Caught a garden error:"
                          + "The tomato plant is wilting!")
    except GardenError as e:
        print(e)


def test_garden_error2():
    try:
        raise GardenError("Caught a garden error:"
                          + "Not enough water in the tank!")
    except GardenError as e:
        print(e)


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    test_plant_error()
    test_water_error()
    test_garden_error1()
    test_garden_error2()
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
