import os
import re
from datetime import datetime

# Function to read data from a file


def read_file(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        return file.readlines()

# Function to write data to a file


def write_data(filename, data):
    with open(filename, "w") as file:
        file.writelines(data)

# Function for login


def login():
    admins = [{'username': 'Admin01', 'password': 'adminAdmin1'},
              {'username': 'Admin02', 'password': 'adminAdmin2'},
              {'username': 'Admin03', 'password': 'adminAdmin3'},
              {'username': 'Admin04', 'password': 'adminAdmin4'}]

    print('Please enter your username and password to access the inventory system.\n')

    username_attempt = 3
    password_attempt = 3
    while username_attempt > 0:
        username = input("Enter username: ").strip()

        if username in [a["username"] for a in admins]:
            while password_attempt > 0:
                password = input("Enter password: ").strip()
                admin_index = [a["username"] for a in admins].index(username)
                if admins[admin_index]["password"] == password:
                    print("[Login successful]")
                    return username
                elif password == "":
                    print("[Password cannot be empty. Please enter again.]\n")
                else:
                    print(f"[Invalid password. You have {password_attempt - 1} attempts left.]\n")
                    password_attempt = password_attempt - 1
            print("[Too many failed attempts. Access denied.]")
            exit()
        elif username == "":
            print("[Username cannot be empty. Please enter again.]\n")
        else:
            print(f"[Invalid username. You have {username_attempt - 1} attempts left.]\n")
            username_attempt = username_attempt - 1
    print("[Too many failed attempts. Access denied.]")
    exit()

# Function to record the order history of the item received from supplier


def log_order_history(item_code, supplier_code, quantity_change):
    current_date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{item_code},{supplier_code},{quantity_change},{current_date_time}"
    with open('Order History.txt', 'a+') as file:
        file.seek(0, os.SEEK_END)
        if file.tell() > 0:
            file.write("\n")
        file.write(entry)

# Function to list all stock for update and distribution


def item_list_for_update_distribution():
    item_cont = []
    items = read_file("Items.txt")
    for line in items:
        line = line.strip()
        item_cont.append(line.split(","))

    header = ["Item Code", "Item Name"]
    print("\n[Item List]\n")
    print(f"{header[0]:<12} {header[1]:<17}")
    print("-" * 25)

    for i in item_cont:
        print("{:<12} {:<17}".format(i[0], i[1]))

# Function to list all stock for update and distribution


def hospital_list_for_distribution():
    hosp_cont = []
    items = read_file("Hospital.txt")
    for line in items:
        line = line.strip()
        hosp_cont.append(line.split(","))

    header = ["Hospital Code", "Hospital Name"]
    print("\n[Hospital List]\n")
    print(f"{header[0]:<15} {header[1]:<20}")
    print("-" * 45)

    for i in hosp_cont:
        print("{:<15} {:<20}".format(i[0], i[1]))

# Function to validate item code and quantity input, and then update quantity


def validate_and_update_quantity():
    item_list_for_update_distribution()
    while True:
        item_code = input("\nEnter item code: ").upper().replace(" ", "")
        if check_item_exists(item_code):
            break
        elif item_code == "":
            print("[Item code cannot be empty. Please enter a valid item code.]\n")
        else:
            print(f"[The item code '{item_code}' is not found. Please enter a valid item code.]\n")

    while True:
        quantity = input("Enter quantity received (Box): ").replace(" ", "")
        if quantity == "":
            print("[Quantity cannot be empty. Please enter a valid quantity.]\n")
            continue
        try:
            quantity = int(quantity)
            if quantity <= 0:
                print("[Quantity cannot be less than zero. Please enter a valid quantity.]\n")
                continue
            break
        except ValueError:
            print("[Invalid input for quantity. Please enter an integer.]\n")
    return update_quantity(item_code, quantity, operation="receive")


# Function to update item quantity


def update_quantity(item_code, quantity, operation="receive"):
    items = read_file("Items.txt")
    updated_items = []
    found = False
    supplier_code = None
    for item in items:
        item_code_existing, item_name, supplier_code_existing, quantity_in_stock = item.strip().split(",")
        if item_code == item_code_existing:
            new_quantity = int(quantity_in_stock) + int(quantity)
            if quantity < 0 and new_quantity < 0:
                print(f"[Insufficient quantity. Current stock: {quantity_in_stock}]\n")
                return False
            if quantity > 0:
                supplier_code = supplier_code_existing
                log_order_history(item_code, supplier_code, quantity)
            updated_items.append(f"{item_code_existing},{item_name},{supplier_code_existing},{new_quantity}\n")
            found = True
        else:
            updated_items.append(item)

    if not found:
        print(f"[The item code '{item_code}' is not found.]")
        return False

    write_data("Items.txt", updated_items)
    if operation == "receive":
        print(f"[Received {quantity} of item {item_code} from supplier {supplier_code}]")
    return True

# Function to check availability


def check_quantity(item_code_input, required_quantity):
    items = read_file("Items.txt")
    for item in items:
        item_code, item_name, supplier_code, quantity_in_stock = item.strip().split(",")
        quantity = int(quantity_in_stock)
        if item_code_input == item_code:
            if quantity >= required_quantity:
                return True, quantity
            else:
                return False, quantity
    return False, 0

# Function to check if item code exists


def check_item_exists(item_code_input):
    items = read_file("Items.txt")
    for item in items:
        item_code, item_name, supplier_code, quantity_in_stock = item.strip().split(",")
        if item_code_input == item_code:
            return True
    return False

# Function to check if hospital code or name exists


def check_hospital_exists(hospital_code_input, hospital_name_input=None):
    hospitals = read_file("Hospital.txt")
    code_exists = False
    name_exists = False
    for hospital in hospitals:
        hospital_code, hospital_name = hospital.strip().split(",")
        if hospital_code_input == hospital_code:
            code_exists = True
        if hospital_name_input and hospital_name_input.lower() == hospital_name.lower():
            name_exists = True
    return code_exists, name_exists

# Function to check if supplier code exists


def check_supplier_code_exists(supplier_code_input):
    suppliers = read_file("Suppliers.txt")
    for supplier in suppliers:
        supplier_code, supplier_name, supplier_contact = supplier.strip().split(",")
        if supplier_code_input == supplier_code:
            return True
    return False

# Function to check if supplier name exists


def check_supplier_name_exists(supplier_name_input):
    suppliers = read_file("Suppliers.txt")
    for supplier in suppliers:
        supplier_code, supplier_name, supplier_contact = supplier.strip().split(",")
        if supplier_name_input.lower() == supplier_name.lower():
            return True
    return False

# Function to check if supplier contact number exists


def check_supplier_contact_exists(supplier_contact_input):
    suppliers = read_file("Suppliers.txt")
    for supplier in suppliers:
        supplier_code, supplier_name, supplier_contact = supplier.strip().split(",")
        if supplier_contact_input == supplier_contact:
            return True
    return False

# Function to validate hospital code, item code and quantity input, and then distribute item


def validate_and_distribute_item():
    hospital_list_for_distribution()
    while True:
        hospital_code_input = input("\nEnter hospital code: ").upper().replace(" ", "")
        code_exists, _ = check_hospital_exists(hospital_code_input)
        if hospital_code_input == "":
            print("[Hospital code cannot be empty. Please enter a valid code.]\n")
        elif code_exists:
            break
        else:
            print(f"[The hospital code '{hospital_code_input}' is not found. Please enter a valid hospital code.]\n")

    item_list_for_update_distribution()
    while True:
        item_code_input = input("\nEnter item code: ").upper().replace(" ", "")
        if item_code_input == "":
            print("[Item code cannot be empty. Please enter a valid code.]\n")
        elif check_item_exists(item_code_input):
            break
        else:
            print(f"[The item code '{item_code_input}' is not found. Please enter a valid item code.]\n")

    while True:
        quantity = input("Enter quantity to distribute: ").replace(" ", "")
        if quantity == "":
            print("[Quantity cannot be empty. Please enter a valid quantity.]\n")
            continue
        try:
            quantity = int(quantity)
            if quantity <= 0:
                print("[Quantity must be positive. Please enter a valid quantity.]\n")
                continue
            available, current_quantity = check_quantity(item_code_input, quantity)
            if available:
                distribute_item(item_code_input, quantity, hospital_code_input)
                break
            else:
                print(f"[Insufficient quantity. Current stock: {current_quantity}]\n")
        except ValueError:
            print("[Invalid input for quantity. Please enter an integer.]\n")

# Function to distribute items to hospitals


def distribute_item(item_code_input, quantity, hospital_code_input):
    update_success = update_quantity(item_code_input, -quantity, operation="distribute")
    if update_success:
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open('distribution.txt', 'a') as file:
            file.write(f"{item_code_input},{hospital_code_input},{quantity},{current_date}\n")
        print(f"[Distributed {quantity} of item {item_code_input} to hospital {hospital_code_input}]")
        print(f"[Updated quantity of item {item_code_input}]")
    else:
        print(f"[Failed to update quantity for item {item_code_input}. Distribution aborted.]")

# Function to count the number of hospital in the txt file


def count_hospitals():
    hospitals = read_file("Hospital.txt")
    return len(hospitals)

# Function to add a new hospital


def add_hospital():
    if count_hospitals() >= 4:
        print("[Cannot add more hospitals. The maximum limit of 4 hospitals has been reached.]")
        return
    while True:
        hospital_code = input("Enter hospital code: ").upper().replace(" ", "").strip()
        if hospital_code:
            break
        else:
            print("[Hospital code cannot be empty. Please enter a valid code.]")
    while True:
        hospital_name = input("Enter hospital name: ").title().strip()
        if hospital_name:
            break
        else:
            print("[Hospital name cannot be empty. Please enter a valid name.]")

    code_exists, name_exists = check_hospital_exists(hospital_code, hospital_name)
    if code_exists and name_exists:
        print(f"[Hospital with code '{hospital_code}' and name '{hospital_name}' already exists.]")
        return
    elif code_exists:
        print(f"[Hospital with code '{hospital_code}' already exists.]")
        return
    elif name_exists:
        print(f"[Hospital with name '{hospital_name}' already exists.]")
        return

    with open('Hospital.txt', 'a+') as file:
        file.seek(0, os.SEEK_END)
        if file.tell() > 0:
            file.write("\n")
        file.write(f"{hospital_code},{hospital_name}")
    print(f"[Added hospital {hospital_name} with code {hospital_code}]")

# Function to add a new supplier


def add_supplier():
    pattern = re.compile(r'^S\d+$')

    while True:
        supplier_code = input("Enter supplier code: ").upper().replace(" ", "")
        if supplier_code == "":
            print("[Supplier code cannot be empty. Please enter a valid code.]\n")
            continue
        elif not (supplier_code and pattern.match(supplier_code)):
            print("[Invalid supplier code format. Please enter a code in the format 'S1', 'S2', etc.]\n")
            continue
        if check_supplier_code_exists(supplier_code):
            print(f"[Supplier with code '{supplier_code}' already exists. Please enter a unique code.]\n")
            continue
        break

    while True:
        supplier_name = input("Enter supplier name: ").title().strip()
        if not supplier_name:
            print("[Supplier name cannot be empty. Please enter a valid name.]\n")
            continue
        if check_supplier_name_exists(supplier_name):
            print(f"[Supplier with name '{supplier_name}' already exists. Please enter a unique name.]\n")
            continue
        break

    while True:
        supplier_contact = input("Enter supplier contact number: ").strip()
        if not supplier_contact or not supplier_contact.isdigit():
            print("[Supplier contact number cannot be empty and must be numeric. Please enter a valid contact number.]\n")
            continue
        if check_supplier_contact_exists(supplier_contact):
            print(
                f"[Supplier contact number '{supplier_contact}' already exists. Please enter a unique contact number.]\n")
            continue
        break

    with open('Suppliers.txt', 'a+') as file:
        file.seek(0, os.SEEK_END)
        if file.tell() > 0:
            file.write("\n")
        file.write(f"{supplier_code},{supplier_name},{supplier_contact}")
    print(f"[Added supplier {supplier_name} with code {supplier_code} and contact number {supplier_contact}]")

# Function to search distribution list based on item code


def search_distribution_list_by_item_code():
    dis_cont = []
    dis_file = read_file("Distribution.txt")
    for line in dis_file:
        line = line.strip()
        dis_cont.append(line.split(","))
    item_cont = []
    item_file = read_file("Items.txt")
    for line in item_file:
        line = line.strip()
        item_cont.append(line[:2])
    while True:
        search_term = input("Enter item code:").upper().replace(" ", "")
        if search_term == "":
            print("[Item code cannot be empty. Please enter a valid item code.]\n")
            continue
        elif search_term not in item_cont:
            print(f"[The item code '{search_term}' is not found.]\n")
            continue
        else:
            result = []
            for i in dis_cont:
                if search_term in i:
                    result.append(i)

            new_result = []
            for item in result:
                found = False
                for items in new_result:
                    if item[0] == items[0] and item[1] == items[1]:
                        items[2] = str(int(item[2]) + int(items[2]))
                        found = True
                        break
                if not found:
                    new_result.append(item[:3])

            if len(result) != 0:
                print(f"\n[Distribution List for Item Code: {search_term}]\n")
                print(f"{'No.':<5}{'Item Code':<11}{'Hospital Code':<15}Total Quantity Distributed (Box)")
                print("-" * 65)
                for x, a in enumerate(new_result, start=1):
                    print(f"{x:<5}{a[0]:<11}{a[1]:<15}{a[2]}")
            else:
                print(f"[No distribution found for item code '{search_term}'.]\n")
            break

# Function to list all available stock


def list_all_stock():
    items = read_file("Items.txt")
    if not items:
        print("[No stock available.]")
    else:
        print("\n[All available stock]\n")
        header = ["No.", "Item Code", "Item Name", "Quantity in Stock (Box)"]
        print(f"{header[0]:<5} {header[1]:<12} {header[2]:<17} {header[3]:<27}")
        print("-" * 60)

        items_list = [item.strip().split(",") for item in items]
        all_items = [item for item in items_list if int(item[3].strip()) > 0]
        all_items.sort(key=lambda x: x[0].strip())

        for idx, item in enumerate(all_items, start=1):
            item_code, item_name, supplier_code, quantity_in_stock = item
            print("{:<5} {:<12} {:<17} {:<27}".format(idx, item_code, item_name, quantity_in_stock))

# Function to print stock quantity less than 25 boxes


def print_low_stock_items():
    items = read_file("Items.txt")
    low_stock_items = [item.strip().split(",") for item in items if int(item.strip().split(",")[3]) < 25]

    if not low_stock_items:
        print("[No items with stock less than 25 boxes.]")
    else:
        print("\n[Items with stock less than 25 boxes]\n")
        header = ["No.", "Item Code", "Item Name", "Quantity in Stock (Box)"]
        print(f"{header[0]:<5} {header[1]:<12} {header[2]:<17} {header[3]:<27}")
        print("-" * 60)

        for idx, item in enumerate(low_stock_items, start=1):
            item_code = item[0].strip()
            item_name = item[1].strip()
            quantity_in_stock = item[3].strip()
            print("{:<5} {:<12} {:<17} {:<27}".format(idx, item_code, item_name, quantity_in_stock))

# Function to choose type of report


def report_choices():
    while True:
        print('\nWhich report would you like to view?')
        print('1. Report of Suppliers with their PPE Equipment')
        print('2. Report of Hospitals with Distribution Items')
        print('3. Overall Transaction Report for the Month\n')
        no_of_report = input('Enter the number of the report:').replace(" ", "")
        if no_of_report == '1':
            print('\n[Report of Suppliers with their PPE Equipment]\n')
            report_suppliers_with_ppe()
            break
        elif no_of_report == '2':
            print('\n[Report of Hospitals with Distribution Items]\n')
            report_hospitals_with_distributions()
            break
        elif no_of_report == '3':
            overall_transaction_report()
            break
        else:
            print("[Invalid choice. Please enter a number between 1 and 3.]")
            continue

# 8.1 Function to print Report of Suppliers with their PPE Equipments


def report_suppliers_with_ppe():

    suppliers = read_file('Suppliers.txt')
    items = read_file('Items.txt')

    supplier_dict = {}
    for supplier in suppliers:
        parts = supplier.strip().split(",")
        if len(parts) >= 3:
            supplier_code, supplier_name, contact = parts[0], parts[1], parts[2]
            supplier_dict[supplier_code] = (supplier_name, contact)

    supplier_items = {}
    for item in items:
        parts = item.strip().split(",")
        if len(parts) >= 4:
            item_code, supplier_code = parts[0], parts[2]
            if supplier_code in supplier_items:
                supplier_items[supplier_code].append(item_code)
            else:
                supplier_items[supplier_code] = [item_code]
        else:
            print(f"Skipping malformed line in Items.txt: {item}")

    report = []

    for supplier_code, details in supplier_dict.items():
        supplier_name, contact = details
        items_supplied = ", ".join(supplier_items.get(supplier_code, []))
        row = (supplier_code, supplier_name, contact, items_supplied)
        report.append(row)

    headers = ["Supplier Code", "Supplier Name", "Contact No.", "Items Supplied"]
    print(f"{headers[0]:<15} {headers[1]:<20} {headers[2]:<15} {headers[3]:<30}")
    print("-"*70)
    for row in report:
        print(f"{row[0]:<15} {row[1]:<20} {row[2]:<15} {row[3]:<30}")
        
# 8.2 Function to print report of Hospitals with distributions


def report_hospitals_with_distributions():
    hospitals = read_file('Hospital.txt')
    distributions = read_file('Distribution.txt')

    if not hospitals:
        print("[No hospital data available.]")
        return

    if not distributions:
        print("[No distribution data available.]")
        return

    hospital_dict = {hospital.strip().split(",")[0]: hospital.strip().split(",")[1] for hospital in hospitals}

    report = {}
    for distribution in distributions:
        item_code, hospital_code, quantity, date = distribution.strip().split(",")
        hospital_name = hospital_dict.get(hospital_code, "Unknown Hospital")

        key = (hospital_code, hospital_name, item_code)
        if key not in report:
            report[key] = 0
        report[key] += int(quantity)

    sorted_hospitals = sorted(hospital_dict.items(), key=lambda x: x[1])

    headers = ["Hospital Code", "Hospital Name", "Item Code", "Quantity (Box)"]
    header_str = "{:<15} {:<32} {:<12} {:<10}".format(*headers)
    print(header_str)
    print("-" * len(header_str))

    for hospital_code, hospital_name in sorted_hospitals:
        if hospital_code not in [k[0] for k in report.keys()]:
            print("{:<15} {:<32} {:<12} {:<10}".format(hospital_code, hospital_name, "-", "0"))
        else:
            for item_code in set(k[2] for k in report.keys() if k[0] == hospital_code):
                total_quantity = report.get((hospital_code, hospital_name, item_code), 0)
                print("{:<15} {:<32} {:<12} {:<10}".format(hospital_code, hospital_name, item_code, total_quantity))
        print()

    if not sorted_hospitals:
        print("[No distribution data to show.]")

# 8.3 Function to print overall transaction report for a selected month


def overall_transaction_report():
    while True:
        try:
            while True:
                selected_month = input("Enter the month (MM): ").replace(" ", "")
                if selected_month == "":
                    print("[Month cannot be empty. Please enter the month in MM format.]")
                    continue
                elif not (selected_month.isdigit() and len(selected_month) == 2):
                    print("[Invalid month format. Please enter the month in MM format.]")
                    continue
                selected_month = int(selected_month)
                if not (1 <= selected_month <= 12):
                    print("[Invalid month. Please enter a number between 1 and 12.]")
                    continue
                break

            while True:
                selected_year = input("Enter the year (YYYY): ").replace(" ", "")
                if selected_year == "":
                    print("[Year cannot be empty. Please enter the year in YYYY format.]")
                    continue
                elif not (selected_year.isdigit() and len(selected_year) == 4):
                    print("[Invalid year format. Please enter the year in YYYY format.]")
                    continue
                selected_year = int(selected_year)
                break

            break

        except ValueError:
            print("[Invalid input format. Please enter valid month and year.]")

    supply_transactions = read_file("Order History.txt")
    distribution_transactions = read_file("Distribution.txt")
    report_lines = []
    found_records = False

    for transaction in distribution_transactions:
        item_code, hospital_code, quantity, date_time = transaction.strip().split(",")
        transaction_date = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
        if transaction_date.month == selected_month and transaction_date.year == selected_year:
            hospital_name = get_hospital_name_by_code(hospital_code)
            item_name = get_item_name_by_code(item_code)
            report_lines.append([date_time, "Distribution", hospital_code, hospital_name, item_code, item_name, quantity])
            found_records = True

    for transaction in supply_transactions:
        item_code, supplier_code, quantity_change, date_time = transaction.strip().split(",")
        transaction_date = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
        if transaction_date.month == selected_month and transaction_date.year == selected_year:
            supplier_name = get_supplier_name_by_code(supplier_code)
            item_name = get_item_name_by_code(item_code)
            report_lines.append([date_time, "Supply", supplier_code, supplier_name, item_code, item_name, quantity_change])
            found_records = True

    if not found_records:
        print(f"[No records found for {selected_month:02}/{selected_year}.]")
        return

    report_lines.sort(key=lambda x: x[0])
    headers = ["Date", "Type", "Code", "Name", "Item Code", "Item Name", "Quantity (Box)"]
    header_format = "{:<20} {:<15} {:<10} {:<32} {:<12} {:<15} {:<10}"

    print(f'\n[Overall Transaction Report for {selected_month:02}/{selected_year}]\n')
    print(header_format.format(*headers))
    print("-" * 125)
    for line in report_lines:
        print(header_format.format(*line))


# Inner function for 8.3


def get_hospital_name_by_code(hospital_code):
    hospitals = read_file("Hospital.txt")
    for hospital in hospitals:
        parts = hospital.strip().split(",")
        if parts[0] == hospital_code:
            return parts[1]
    return "Unknown Hospital"

# Inner function for 8.3


def get_supplier_name_by_code(supplier_code):
    suppliers = read_file("Suppliers.txt")
    for supplier in suppliers:
        parts = supplier.strip().split(",")
        if parts[0] == supplier_code:
            return parts[1]
    return "Unknown Supplier"

# Inner function for 8.3


def get_item_name_by_code(item_code):
    items = read_file("Items.txt")
    for item in items:
        parts = item.strip().split(",")
        if parts[0] == item_code:
            return parts[1]
    return "Unknown Item"


# Main menu


def main():
    username = login()
    while True:
        print("\nMenu:")
        print("1. Update item quantities")
        print("2. Distribute items to hospitals")
        print("3. Add a new hospital")
        print("4. Add a new supplier")
        print("5. Search distribution list based on item code")
        print("6. List all available stock")
        print("7. Items required to be restocked")
        print("8. Report")
        print("9. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            validate_and_update_quantity()
        elif choice == '2':
            validate_and_distribute_item()
        elif choice == '3':
            add_hospital()
        elif choice == '4':
            add_supplier()
        elif choice == '5':
            search_distribution_list_by_item_code()
        elif choice == '6':
            list_all_stock()
        elif choice == '7':
            print_low_stock_items()
        elif choice == '8':
            report_choices()
        elif choice == '9':
            print(f"\n[User {username} has logged out.]")
            print(f"[Exiting the system...]")
            break
        else:
            print("[Invalid choice. Please enter a number between 1 and 9.]")


if __name__ == "__main__":
    main()
