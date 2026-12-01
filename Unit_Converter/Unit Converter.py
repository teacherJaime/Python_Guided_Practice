#Unit Converter
print("Select the conversion you want to perform:")
print("Distance: 1")
print("Weight: 2")
print("Temperature: 3")
print("Volume: 4")
choice = input("Enter your choice (1/2/3/4): ")
if choice == '1':
    print("Distance Conversion:")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    distance_choice = input("Enter your choice (1, 2): ")
    if distance_choice == '1':
        km = float(input("Enter distance in kilometers: "))
        miles = km * 0.621371
        print(f"{km} kilometers is equal to {miles} miles.")
    elif distance_choice == '2':
        miles = float(input("Enter distance in miles: "))
        km = miles / 0.621371
        print(f"{miles} miles is equal to {km} kilometers.")
    else:
        print("Invalid choice for distance conversion.")
if choice == '2':
    print("Weight Conversion:")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")
    weight_choice = input("Enter your choice (1, 2): ")
    if weight_choice == '1':
        kg = float(input("Enter weight in kilograms: "))
        pounds = kg * 2.20462
        print(f"{kg} kilograms is equal to {pounds} pounds.")
    elif weight_choice == '2':
        pounds = float(input("Enter weight in pounds: "))
        kg = pounds / 2.20462
        print(f"{pounds} pounds is equal to {kg} kilograms.")
    else:
        print("Invalid choice for weight conversion.")
if choice == '3':
    print("Temperature Conversion:")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    temp_choice = input("Enter your choice (1, 2): ")
    if temp_choice == '1':
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C is equal to {fahrenheit}°F.")
    elif temp_choice == '2':
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F is equal to {celsius}°C.")
    else:
        print("Invalid choice for temperature conversion.")
if choice == '4':
    print("Volume Conversion:")
    print("1. Liters to Gallons")
    print("2. Gallons to Liters")
    volume_choice = input("Enter your choice (1, 2): ")
    if volume_choice == '1':
        liters = float(input("Enter volume in liters: "))
        gallons = liters * 0.264172
        print(f"{liters} liters is equal to {gallons} gallons.")
    elif volume_choice == '2':
        gallons = float(input("Enter volume in gallons: "))
        liters = gallons / 0.264172
        print(f"{gallons} gallons is equal to {liters} liters.")
    else:
        print("Invalid choice for volume conversion.")