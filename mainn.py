import deff as d

# --- البرنامج الرئيسي ---
try:

    while True:
        choice = input("Select an option (1: View, 2: Update, 3: Delete, 4: Insert 5: Exit): ")

        if choice == "1":
            d.read_all()

        elif choice == "2":
            record_id = input("Enter the ID to update: ")
            new_fn = input("Enter new first name: ")
            new_ln = input("Enter new last name: ")
            new_age = int(input("Enter new age: "))
            d.update_data(record_id, new_fn, new_ln, new_age)

        elif choice == "3":
            record_id = input("Enter the ID to delete: ")
            d.delete_data(record_id)

        elif choice == "4":
            fn = input("Enter first name: ")
            ln = input("Enter last name: ")
            age = int(input("Enter age: "))
            d.insert_data(fn, ln, age)

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

except (Exception, d.psycopg2.Error) as error:
    print("Error>>", error)

print("Program ended.")