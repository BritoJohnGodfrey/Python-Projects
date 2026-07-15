def length_converter():
    print("\nLength Converter")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")

    choice = input("Choose: ")

    if choice == "1":
        km = float(input("Enter Kilometers: "))
        print("Miles =", round(km * 0.621371, 2))

    elif choice == "2":
        miles = float(input("Enter Miles: "))
        print("Kilometers =", round(miles / 0.621371, 2))


def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")

    choice = input("Choose: ")

    if choice == "1":
        kg = float(input("Enter Kilograms: "))
        print("Pounds =", round(kg * 2.20462, 2))

    elif choice == "2":
        pounds = float(input("Enter Pounds: "))
        print("Kilograms =", round(pounds / 2.20462, 2))


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose: ")

    if choice == "1":
        c = float(input("Enter Celsius: "))
        print("Fahrenheit =", round((c * 9/5) + 32, 2))

    elif choice == "2":
        f = float(input("Enter Fahrenheit: "))
        print("Celsius =", round((f - 32) * 5/9, 2))


while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        length_converter()

    elif choice == "2":
        weight_converter()

    elif choice == "3":
        temperature_converter()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")