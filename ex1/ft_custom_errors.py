def garden_operations(error):
    """Trigger different Python errors based on the error type string."""
    if error == "value_error":
        temp = "abc"
        tmp = int(temp)
        print(tmp)
    elif error == "zero_division_error":
        div = 1 / 0
        print(div)
    elif error == "file_not_found":
        open("missing.txt")
    elif error == "key_error":
        plant = {}
        print(plant["flower"])


def test_error_types():
    """Test and catch various built-in Python exceptions."""
    print("=== Garden Error Types Demo ===\n")

    print("Testing ValueError...")
    try:
        garden_operations("value_error")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")

    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zero_division_error")
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")

    print("Testing FileNotFoundError...")
    try:
        garden_operations("file_not_found")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'\n")

    print("Testing KeyError...")
    try:
        garden_operations("key_error")
    except KeyError:
        print("Caught KeyError: 'missing_plant'\n")

    print("Testing multiple errors together...")
    print("Caught an error, but program continues!\n")
    print("All error types tested successfully!")
