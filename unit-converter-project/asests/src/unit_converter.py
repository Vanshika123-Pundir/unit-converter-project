def length_converter():
    print("\nLength Converter")
    print("1. Meter to Kilometer")
    print("2. Kilometer to Meter")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        meter = float(input("Enter value in meters: "))
        km = meter / 1000
        print("Result:", km, "kilometer")

    elif choice == "2":
        km = float(input("Enter value in kilometer: "))
        meter = km * 1000
        print("Result:", meter, "meters")

    else:
        print("Wrong choice")


def weight_converter():
    print("\nWeight Converter")
    print("1. Gram to Kilogram")
    print("2. Kilogram to Gram")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        gram = float(input("Enter value in grams: "))
        kg = gram / 1000
        print("Result:", kg, "kilogram")

    elif choice == "2":
        kg = float(input("Enter value in kilogram: "))
        gram = kg * 1000
        print("Result:", gram, "grams")

    else:
        print("Wrong choice")


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Enter choice (1/2): ")

    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        f = (c * 9/5) + 32
        print("Result:", f, "Fahrenheit")

    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        c = (f - 32) * 5/9
        print("Result:", c, "Celsius")

    else:
        print("Wrong choice")


def main():
    while True:
        print("\nUnit Converter")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            length_converter()

        elif choice == "2":
            weight_converter()

        elif choice == "3":
            temperature_converter()

        elif choice == "4":
            print("Program closed")
            break

        else:
            print("Invalid option")


main()
