def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> None:
    try:
        if type(plant_name) is None or plant_name == "":
            raise ValueError("Error: Plant name cannot be empty!")
        elif water_level < 1:
            raise ValueError(f"Error: Water level {water_level} \
is too low (min 1)")
        elif water_level > 10:
            raise ValueError(f"Error: Water level {water_level} \
is too high (max 10)")
        elif sunlight_hours < 2:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} \
is too low (min 2)")
        elif sunlight_hours > 12:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} \
is too high (max 12)")
        else:
            print(f"Plant '{plant_name}' is healthy!")
    except ValueError as e:
        print(e)


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===")
    print("\nTesting good values...")
    check_plant_health("tomato", 4, 5)
    print("\nTesting empty plant name...")
    check_plant_health(None, 4, 5)
    print("\nTesting bad water level...")
    check_plant_health("tomato", 15, 2)
    print("\nTesting bad sunlight hours...")
    check_plant_health("tomato", 10, 0)
    print("\nAll error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
