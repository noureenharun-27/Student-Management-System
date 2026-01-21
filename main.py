import pandas as pd

# Load existing student data
try:
    data = pd.read_csv("students.csv")
except FileNotFoundError:
    data = pd.DataFrame(columns=["Name", "Math", "Science", "English", "Attendance"])

# Main menu
def show_menu():
    print("\n--- Student Management System ---")
    print("1. View Students")
    print("2. Add Student")
    print("3. Remove Student")
    print("4. Exit")

# View all students
def view_students():
    if data.empty:
        print("No students in the system yet.")
    else:
        print(data)

# Add student
def add_student():
    name = input("Enter Name: ")
    math = int(input("Math marks: "))
    science = int(input("Science marks: "))
    english = int(input("English marks: "))
    attendance = int(input("Attendance %: "))
    global data
    data = pd.concat([data, pd.DataFrame([[name, math, science, english, attendance]], 
                                        columns=data.columns)], ignore_index=True)
    data.to_csv("students.csv", index=False)
    print(f"{name} added successfully!")

# Remove student
def remove_student():
    name = input("Enter the name of the student to remove: ")
    global data
    if name in data['Name'].values:
        data = data[data['Name'] != name]
        data.to_csv("students.csv", index=False)
        print(f"{name} removed successfully!")
    else:
        print(f"No student found with name {name}")

# Run the program
while True:
    show_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        view_students()
    elif choice == "2":
        add_student()
    elif choice == "3":
        remove_student()
    elif choice == "4":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-4.")
