print("Unit Converter Menu:")
print("1: Kilometers to Miles")
print("2: Celsius to Fahrenheit")

choice = input("Enter choice (1 or 2): ")

if choice == '1':
    km = float(input("Enter distance in KM: "))
    miles = km * 0.621371
    print(f"{km} KM is {miles:.1f} Miles")
    
elif choice == '2':
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is {fahrenheit:.1f}°F")
    
else:
    print("Invalid choice")
