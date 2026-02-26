class GardenError(Exception):
    """Base class for all garden-related custom errors."""
    pass


class PlantError(GardenError):
    """Error raised when there is a plant problem."""
    pass


class WaterError(GardenError):
    """Error raised when there is a water problem."""
    pass


def check_error(error):
    """Raise a specific garden error based on the input string."""
    if error == "plant":
        raise PlantError(" The tomato plant is wilting!")
    elif error == "water":
        raise WaterError(" Not enough water in the tank!")


def test_errors():
    """Test custom garden exceptions and demonstrate error handling."""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        check_error("plant")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        check_error("water")
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")
    try:
        check_error("plant")
    except GardenError as e:
        print(f"Caught a garden error: {e}")

    try:
        check_error("water")
    except GardenError as e:
        print(f"Caught a garden error: {e}\n")

    print("All custom error types work correctly!")
