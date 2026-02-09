def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    try:
        for p in plant_list:
            if type(p) is str:
                print(f"Watering {p}")
            else:
                raise Exception(f"Error: Cannot water {p} - invalid plant!")
    except Exception as error:
        print(error)
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    good = ["tomato", "lettuce", "carrots"]
    bad = ["tomato", None, "carrots"]
    print("=== Garden Watering System ===")
    print("\nTesting normal watering...")
    water_plants(good)
    print("Watering completed successfully!\n")
    print("Testing with error...")
    water_plants(bad)
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
