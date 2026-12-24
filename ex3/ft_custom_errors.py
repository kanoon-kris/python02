#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or "Unknown plant error")


class PlantError(GardenError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or "Unknown plant error")


class WaterError(GardenError):
    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or "Unknown plant error")


def test_custom_error_types() -> None:
    plant_error: PlantError = PlantError("The tomato plant is wilting!")
    water_error: WaterError = WaterError("Not enough water in the tank!")
    error_list = [plant_error, water_error]
    for error in error_list:
        print(f"Testing {error.__class__.__name__}...")
        try:
            raise error
        except WaterError as e:
            print(f"Caught WaterError: {e}")
        except PlantError as e:
            print(f"Caught PlantError: {e}")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        print()
    print("Testing catching all garden errors...")
    for error in error_list:
        try:
            raise error
        except GardenError as e:
            print(f"Caught GardenError: {e}")
        except WaterError as e:
            print(f"Caught WaterError: {e}")
        except PlantError as e:
            print(f"Caught PlantError: {e}")
    print()


def main() -> None:
    print("=== Custom Garden Errors Demo ===", end="\n\n")
    test_custom_error_types()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
