#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or "Unknown plant error")


class PlantError(GardenError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or "Unknown plant error")


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(
                    "Caught PlantError: "
                    f"Invalid plant name to water: '{plant_name}'",
                )


def test_watering_system() -> None:
    def water_cycling_plants_helper(plant_list: list[str]) -> None:
        try:
            for name in plant_list:
                water_plant(name)
        except PlantError as e:
            print(e)
            print(".. ending tests and returning to main")
            return
        finally:
            print("Closing watering system", end="\n\n")

    print("=== Garden Watering System ===", end="\n\n")
    print("Testing valid plants...")
    print("Opening watering system")
    valid_plant_names = ["Tomato", "Lettuce", "Carrots"]
    water_cycling_plants_helper(valid_plant_names)
    invalid_plant_names = ["Tomato", "lettuce"]
    water_cycling_plants_helper(invalid_plant_names)
    print("Cleanup always happens, even with errors!")


def main() -> None:
    test_watering_system()


if __name__ == "__main__":
    main()
