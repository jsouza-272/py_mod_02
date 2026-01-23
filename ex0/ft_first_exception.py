def check_temperature(temp_str: str) -> None:
    try:
        t = int(temp_str)
        if t < 0:
            print(f"Error: {t}°C is too cold for plants (min 0°C)")
        elif t > 40:
            print(f"Error: {t}°C is too hot for plants (max 40°C)")
        else:
            print(f"Temperature {t}°C is perfect for plants!")
    except ValueError:
        print(f"Error: {temp_str} is not a valid number")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print("\nTesting temperature: 25")
    check_temperature("25")
    print("\nTesting temperature: abc")
    check_temperature("abc")
    print("\nTesting temperature: 100")
    check_temperature("100")
    print("\nTesting temperature: -50")
    check_temperature("-50")
    print("\nAll tests completed - program didn't crash!")
