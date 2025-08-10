def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def cm_to_inches(cm):
    return cm * 0.393701

def inches_to_cm(inches):
    return inches / 0.393701

def show_menu():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Centimeters to Inches")
    print("4. Inches to Centimeters")
    print("5. Exit")

while True:
    show_menu()
    
    choice = input("Choose an option (1-5): ")

    if choice == '1':
        km = float(input("Enter distance in kilometers: "))
        print(f"{km} km = {km_to_miles(km):.2f} miles")

    elif choice == '2':
        miles = float(input("Enter distance in miles: "))
        print(f"{miles} miles = {miles_to_km(miles):.2f} km")

    elif choice == '3':
        cm = float(input("Enter length in centimeters: "))
        print(f"{cm} cm = {cm_to_inches(cm):.2f} inches")

    elif choice == '4':
        inches = float(input("Enter length in inches: "))
        print(f"{inches} inches = {inches_to_cm(inches):.2f} cm")

    elif choice == '5':
        print("Exiting Unit Converter. Goodbye!")
        break

    else:
        print("Invalid option. Please choose between 1 and 5.")
