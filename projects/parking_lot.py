two_wheeler_parking = {}
four_wheeler_parking = {}
max_two_wheeler = 10
max_four_wheeler = 10
rate_two = 10
rate_four = 30
def add_car(parking_dict, max_slots):
    if len(parking_dict) >= max_slots:
        print("Parking full. No slots available.\n")
        return

    car_no_plate = input("Enter vehicle number plate: ")
    if car_no_plate in parking_dict:
        print("This vehicle is already parked.\n")
        return
    
    time_in = input("Enter time of entering (e.g., 0900 or 1430): ")
    parking_dict[car_no_plate] = time_in
    print("Vehicle added successfully.\n")
def print_coupon(parking_dict, rate):
    car_no_plate = input("Enter vehicle number plate to print coupon: ")
    if car_no_plate in parking_dict:
        time_in = parking_dict[car_no_plate]
        time_out = input("Enter time of exit (e.g., 0930 or 1500): ")

        try:
            in_hour = int(time_in[:2])
            in_min = int(time_in[2:])
            out_hour = int(time_out[:2])
            out_min = int(time_out[2:])
        except:
            print("Invalid time format. Use HHMM (like 0945).\n")
            return

        total_in_min = in_hour * 60 + in_min
        total_out_min = out_hour * 60 + out_min
        duration = total_out_min - total_in_min

        if duration <= 0:
            print("Invalid: Exit time is before or same as entry.\n")
            return

        fee = (duration // 60) * rate
        if duration % 60 > 0:
            fee += rate  

        print("\n--- Parking Coupon ---")
        print(f"Vehicle Number Plate : {car_no_plate}")
        print(f"Time In              : {time_in}")
        print(f"Time Out             : {time_out}")
        print(f"Duration             : {duration} minutes")
        print(f"Parking Fee          : ₹{fee}\n")
    else:
        print("Vehicle not found.\n")
def see_remaining(parking_dict, max_slots):
    print(f"Remaining parking slots: {max_slots - len(parking_dict)}/{max_slots}\n")
def remove_car(parking_dict):
    car_no_plate = input("Enter vehicle number plate to remove: ")
    if car_no_plate in parking_dict:
        del parking_dict[car_no_plate]
        print("Vehicle removed successfully.\n")
    else:
        print("Vehicle not found.\n")
def list_all(parking_dict):
    if not parking_dict:
        print("No vehicles currently parked.\n")
        return
    
    print("--- All Parked Vehicles ---")
    for plate, time in parking_dict.items():
        print(f"{plate} | Time In: {time}")
    print()
def search_vehicle(parking_dict):
    car_no_plate = input("Enter vehicle number plate to search: ")
    if car_no_plate in parking_dict:
        print(f"Vehicle {car_no_plate} found. Time In: {parking_dict[car_no_plate]}\n")
    else:
        print("Vehicle not found.\n")
def update_time(parking_dict):
    car_no_plate = input("Enter vehicle number plate to update time: ")
    if car_no_plate in parking_dict:
        new_time = input("Enter new time of entering: ")
        parking_dict[car_no_plate] = new_time
        print("Time updated successfully.\n")
    else:
        print("Vehicle not found.\n")
def vehicle_menu(parking_dict, max_slots, rate, vehicle_type):
    while True:
        print(f"====== {vehicle_type.upper()} PARKING MENU ======")
        print("1. Add vehicle")
        print("2. Print coupon")
        print("3. See remaining parking")
        print("4. Remove vehicle")
        print("5. List all parked vehicles")
        print("6. Search vehicle")
        print("7. Update entry time")
        print("8. Back to main menu")
        ch = input("Choose option (1-8): ")
        if ch == "1":
            add_car(parking_dict, max_slots)
        elif ch == "2":
            print_coupon(parking_dict, rate)
        elif ch == "3":
            see_remaining(parking_dict, max_slots)
        elif ch == "4":
            remove_car(parking_dict)
        elif ch == "5":
            list_all(parking_dict)
        elif ch == "6":
            search_vehicle(parking_dict)
        elif ch == "7":
            update_time(parking_dict)
        elif ch == "8":
            print("Returning to main menu...\n")
            break
        else:
            print("Invalid option. Try again.\n")
def main_menu():
    while True:
        print("====== MAIN PARKING SYSTEM ======")
        print("1. Two-Wheeler Parking")
        print("2. Four-Wheeler Parking")
        print("3. Exit")
        ch = input("Choose option (1-3): ")
        if ch == "1":
            vehicle_menu(two_wheeler_parking, max_two_wheeler, rate_two, "Two-Wheeler")
        elif ch == "2":
            vehicle_menu(four_wheeler_parking, max_four_wheeler, rate_four, "Four-Wheeler")
        elif ch == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Try again.\n")
main_menu()
