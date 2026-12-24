#!/usr/bin/env python3

DEG_C = "\N{DEGREE CELSIUS}"    # To define the symbol, ℃


def input_temperature(temp_str: str) -> int:
    try:
        temp_int: int = int(temp_str)
    except ValueError:
        raise ValueError(
                f"invalid literal for int() with base 10: '{temp_str}'"
            )
    return temp_int


def test_temperature() -> None:
    data: list[str] = ["25", "abc"]
    for datum in data:
        try:
            print(f"Input data is '{datum}'")
            print(
                f"Temperature is now {input_temperature(datum)}{DEG_C}",
                end="\n\n"
            )
        except Exception as e:
            print(
                "Caught input_temperature error:",
                e,
                end="\n\n"
            )


def main() -> None:
    print("=== Garden Temperature ===", end="\n\n")
    test_temperature()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
