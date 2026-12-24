#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
            return
        case 1:
            0 / 0
            return
        case 2:
            with open("/non/existent/file", "r"):
                pass
            return
        case 3:
            print("abc" + 0)
            return
        case _:
            return


def test_error_types() -> None:
    def display_error(error: Exception) -> None:
        print(f"Caught {error.__class__.__name__}: {error}")

    numbers = [0, 1, 2, 3, 4]
    for operation_number in numbers:
        print(f"Testing operation {operation_number}...")
        try:
            garden_operations(operation_number)
        except ValueError as e:
            display_error(e)
        except ZeroDivisionError as e:
            display_error(e)
        except FileNotFoundError as e:
            display_error(e)
        except TypeError as e:
            display_error(e)
        else:
            print("Operation completed successfully", end="\n\n")


def main() -> None:
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("All error types tested successfully!")


if __name__ == "__main__":
    main()
