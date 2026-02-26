def water_plants(plant_list):
    """Water each plant in the list and ensure cleanup always runs."""
    print("Opening watering system")
    try:
        for plant in plant_list:
            print("Watering " + plant)
    except TypeError:
        print("Error: Cannot water None - invalid plant!")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system():
    """Test the watering system with valid and invalid plant data."""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing normal watering...")
    plants = ["tomato", "lettuce", "carrots"]
    water_plants(plants)
    print("Watering completed successfully!\n")

    print("Testing with error...")
    plants = ["tomato", None]
    water_plants(plants)

    print()
    print("Cleanup always happens, even with errors!")
