#Attandance Tracker
student_name = ""
student_status = ""
def show_menu():
    print("\n-----Attandance tracker----")
    print("1.Add Attandance")
    print("2.View Attandance")
    print("3.Exit")
def add_attandance():
    global student_name
    global student_status
    student_name = input("Enter Student name:")
    student_status = input("Enter status(present/Absent):")
    print("Attandance added successfully")
def view_attandance():
    if student_name == "":
        print("No attandance record found.")
    else:
        print(student_name, "-",student_status)
def main():
    while True:
        show_menu()
        choice = input("Enter your choice:")
        if choice == "1":
            add_attandance()
        elif choice == "2":
            view_attandance()
        elif choice == "3":
            print("Exiting the program")
            break
        else:
            print("Invalid Choice. Try Again")
main()
