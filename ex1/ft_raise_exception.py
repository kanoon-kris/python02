#!/usr/bin/env python3

DEG_C = "\N{DEGREE CELSIUS}"    # To define the symbol, ℃


def input_temperature(temp_str: str) -> int:
    try:
        temp_int: int = int(temp_str)
    except ValueError:
        raise ValueError(
                f"invalid literal for int() with base 10: '{temp_str}'"
            )
    if temp_int < 0:
        raise Exception(
                f"{temp_int}{DEG_C}  is too cold for plants (min 0{DEG_C} )"
            )
    elif temp_int > 40:
        raise Exception(
                f"{temp_int}{DEG_C}  is too hot for plants (max 40{DEG_C} )"
            )
    else:
        return temp_int


def test_temperature() -> None:
    data: list[str] = ["25", "abc", "100", "-50"]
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
    print("=== Garden Temperature Checker ===", end="\n\n")
    test_temperature()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
