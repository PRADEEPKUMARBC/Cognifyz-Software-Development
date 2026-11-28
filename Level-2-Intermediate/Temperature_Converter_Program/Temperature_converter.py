print("=" * 40)
print("WELCOME TO TEMPERATURE CONVERTER")
print("=" * 40)

print("1. Convert from Celsius to Fahrenheit.")
print("2. Convert from Fahrenheit to Celsius.")

option = int(input("Choose conversion (1 or 2) : "))

if option == 1:
    Celsius = float(input("Enter the Temperature in Celsius : "))

    Fahrenheit = (Celsius * 9/5) + 32

    print("Temperature in Fahrenheit : ", Fahrenheit)

elif option == 2:
    Fahrenheit = float(input("Enter the Temperature in Fahrenheit : "))

    Celsius = (Fahrenheit - 32) * 5 / 9

    print("Temperature in Celsius : ", Celsius)

else:
    print("Invalid Option select 1 or 2")