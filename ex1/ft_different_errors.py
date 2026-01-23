def garden_operations(test: int) -> None:
    if test == 0:
        print("\nTesting ValueError...")
        try:
            x = int('a')
            print(x)
        except ValueError:
            print("Caught ValueError: invalid literal for int()")
    if test == 1:
        print("\nTesting ZeroDivisionError...")
        try:
            x = 10 / 0
            print(x)
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
    if test == 2:
        print("\nTesting FileNotFoundError...")
        try:
            file = open("missing.txt", "r", encoding="utf-8")
            file.read()
            file.close()
        except FileNotFoundError:
            print("Caught FileNotFoundError: No such file 'missing.txt'")
    if test == 3:
        print("\nTesting KeyError...")
        try:
            a = {
                "f": 1,
                "g": 2
                }
            print(a['missing_plant'])
        except KeyError:
            print("Caught KeyError: 'missing\\_plant'")
    if test == 4:
        print("\nTesting multiple errors together...")
        try:
            x = int('a')
            print(x)
            x = 10 / 0
            print(x)
            with open("missing.txt", "r", encoding="utf-8") as file:
                file.read()
            a = {}
            print(a["missing_plant"])
        except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
            print("Caught an error, but program continues!")


def test_error_types() -> None:
    i = 0
    print("=== Garden Error Types Demo ===")
    while i < 5:
        garden_operations(i)
        i += 1
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
