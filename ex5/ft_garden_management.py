class GardenError(Exception):
    """Base class for garden-related errors."""
    pass


class PlantError(GardenError):
    """Raised when a plant-related issue occurs."""
    pass


class WaterError(GardenError):
    """Raised when a water-related issue occurs."""
    pass


class GardenManager():
    """Manage garden plants, watering system, and health checks."""

    def __init__(self):
        """Initialize garden manager with empty plant list."""
        self.plants = []

    def add_plant(self, name, water_level, sunlight):
        """Add a plant to the garden with basic validation."""
        try:
            if name == "":
                raise PlantError("Plant name cannot be empty!")
            self.plants.append({
                "name": name,
                "water_level": water_level,
                "sunlight": sunlight
            })
            print(f"Added {name} successfully")
        except PlantError as e:
            print(f"Error adding plant: {e}")

    def watering_plants(self, water_tank):
        """Water all plants if enough water is available."""
        total_water = 0
        for plant in self.plants:
            total_water += plant['water_level']
        if total_water > water_tank:
            raise GardenError("Not enough water in tank")
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant['name']} - success")
        finally:
            print("Closing watering system (cleanup)")

    def plant_health(self):
        """Check plant health based on water and sunlight levels."""
        try:
            for plant in self.plants:
                if plant['water_level'] > 10:
                    raise PlantError(
                        f"Water level "
                        f"{plant['water_level']} is too high (max 10)"
                    )
                elif plant['water_level'] < 1:
                    raise PlantError(
                        f"Sunlight hours "
                        f"{plant['water_level']} is too low (min 2)"
                    )
                elif plant['sunlight'] > 12:
                    raise PlantError(
                        f"Sunlight hours "
                        f"{plant['sunlight']} is too low (max 12)"
                    )
                elif plant['sunlight'] < 2:
                    raise PlantError(
                        f"Sunlight hours "
                        f"{plant['sunlight']} is too low (min 2)"
                    )
                print(
                    f"tomato: healthy (water: "
                    f"{plant['water_level']}, sun: {plant['sunlight']})"
                )
        except PlantError as e:
            print(f"Error checking {plant['name']}: {e}")


def test():
    """Run a full test of the garden management system."""
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    gm = GardenManager()
    gm.add_plant("tomato", 5, 8)
    gm.add_plant("lettuce", 15, 8)
    gm.add_plant("", 15, 8)
    print()
    print("Watering plants...")
    gm.watering_plants(22)
    print()
    print("Checking plant health...")
    gm.plant_health()
    print()
    print("Testing error recovery...")
    try:
        gm.watering_plants(15)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print("System recovered and continuing...\n")
    print("Garden management system test complete!")
