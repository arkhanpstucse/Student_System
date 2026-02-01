# main.py
import storage
import logic


def main():
    print("Welcome to the Student Record Management System!")
    students = storage.load_records()
    print(f"Loading student records... Done!")

    while True:
        print("\n=========== MENU ===========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Remove Student")
        print("5. Exit")
        print("============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = logic.validate_input("Enter Student Name: ", "Name must be a string.")
            roll = logic.validate_input("Enter Roll Number: ", "Roll number must be an integer.", int)

            if logic.is_duplicate(roll, students):
                print("Error: Roll number already exists for another student.")
            else:
                email = logic.validate_input("Enter Email: ", "Invalid email.")
                dept = logic.validate_input("Enter Department: ", "Invalid department.")

                students.append({"name": name, "roll": roll, "email": email, "dept": dept})
                storage.save_records(students)
                print("Student record added successfully!")

        elif choice == "2":
            if not students:
                print("No records found.")
            else:
                print("\n===== All Students =====")
                for i, s in enumerate(students, 1):
                    print(
                        f"{i}. Name : {s['name']}\n   Roll : {s['roll']}\n   Email : {s['email']}\n   Dept : {s['dept']}")
                print("========================")

        elif choice == "3":
            query = input("Enter search term (name/email): ")
            results = logic.search_students(students, query)
            if results:
                for s in results:
                    print(f"\nName : {s['name']}\nRoll : {s['roll']}\nEmail : {s['email']}\nDept : {s['dept']}")
            else:
                print("No matches found.")

        elif choice == "4":
            roll_to_del = input("Enter the roll number to delete: ")
            found = False
            for s in students:
                if s['roll'] == roll_to_del:
                    confirm = input(f"Are you sure you want to delete {s['name']}? (y/n): ")
                    if confirm.lower() == 'y':
                        students.remove(s)
                        storage.save_records(students)
                        print("Student record deleted successfully!")
                    found = True
                    break
            if not found:
                print("Error: Student with that roll number not found.")

        elif choice == "5":
            print("Thank you for using the Student Record Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()