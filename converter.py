import argparse


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert a temperature between Celsius and Fahrenheit."
    )
    parser.add_argument(
        "--mode",
        required=True,
        help="c2f = Celsius to Fahrenheit, f2c = Fahrenheit to Celsius",
    )
    parser.add_argument(
        "--degrees",
        required=True,
        help="the temperature to convert, e.g. 37",
    )
    args = parser.parse_args()

    degrees = float(args.degrees)

    if args.mode == "c2f":
        result = celsius_to_fahrenheit(degrees)
        print(f"{degrees} °C = {result:.2f} °F")
    elif args.mode == "f2c":
        result = fahrenheit_to_celsius(degrees)
        print(f"{degrees} °F = {result:.2f} °C")