students = [
    {"id": "STU101", "name": "Rajitha venturi", "age": 20, "place": "Tuni", "course": "Python"},
    {"id": "STU102", "name": "Punyavathi", "age": 19, "place": "Tuni", "course": "Artificial Intelligence"},
    {"id": "STU103", "name": "Sameena", "age": 17, "place": "Vizag", "course": "Machine Learning"}
]

filename = "student_data.txt"
next_id = 104


def save_data():
    try:
        with open(filename, "w") as file:
            for s in students:
                file.write(
                    s["id"] + "|" + s["name"] + "|" +
                    str(s["age"]) + "|" + s["place"] + "|" +
                    s["course"] + "\n"
                )
    except OSError:
        print("Unable to save student data!")


def load_data():
    global next_id

    try:
        with open(filename, "r") as file:
            students.clear()

            for line in file:
                data = line.strip().split("|")

                if len(data) == 5:
                    try:
                        student = {
                            "id": data[0],
                            "name": data[1],
                            "age": int(data[2]),
                            "place": data[3],
                            "course": data[4]
                        }

                        students.append(student)

                        number = int(data[0][3:])
                        if number >= next_id:
                            next_id = number + 1

                    except ValueError:
                        print("Invalid record skipped!")

    except FileNotFoundError:
        save_data()

    except OSError:
        print("Unable to read student data!")


# INSERT STUDENT
def insert_student():
    global next_id

    print("\n========== INSERT STUDENT ==========")

    name = input("Enter Name: ").strip().title()
    age = input("Enter Age: ").strip()
    place = input("Enter Place: ").strip().title()
    course = input("Enter Course: ").strip().title()

    if not name or not age or not place or not course:
        print("All Fields Are Required!")
        return

    if not age.isdigit() or int(age) <= 0:
        print("Please Enter Valid Age!")
        return

    student_id = "STU" + str(next_id)

    student = {
        "id": student_id,
        "name": name,
        "age": int(age),
        "place": place,
        "course": course
    }

    students.append(student)
    next_id += 1

    save_data()

    print("\nStudent Inserted Successfully!")
    print("Generated Student ID:", student_id)


# SELECT STUDENT
def select_student():
    print("\n========== SELECT STUDENT ==========")

    sid = input("Enter Student ID: ").strip().upper()

    for s in students:
        if s["id"] == sid:
            print("\n========== STUDENT DETAILS ==========")
            print("Student ID :", s["id"])
            print("Name       :", s["name"])
            print("Age        :", s["age"])
            print("Place      :", s["place"])
            print("Course     :", s["course"])
            print("=====================================")
            return

    print("Please Enter Correct Student ID!")


# DISPLAY ALL STUDENTS
def display_students():

    print("\n========== ALL STUDENTS DETAILS ==========")

    if len(students) == 0:
        print("No Student Records Found!")
        return

    print("-" * 85)

    print("{:<10} {:<22} {:<8} {:<15} {:<25}".format(
        "ID", "NAME", "AGE", "PLACE", "COURSE"
    ))

    print("-" * 85)

    for s in students:
        print("{:<10} {:<22} {:<8} {:<15} {:<25}".format(
            s["id"],
            s["name"],
            s["age"],
            s["place"],
            s["course"]
        ))

    print("-" * 85)
    print("Total Students:", len(students))
    print("==========================================")


def update_student():
    print("\n========== UPDATE STUDENT ==========")

    sid = input("Enter Student ID: ").strip().upper()

    for s in students:
        if s["id"] == sid:

            print("\nStudent Found!")
            print("Press Enter to Keep Old Details.")

            name = input("Enter New Name: ").strip()
            age = input("Enter New Age: ").strip()
            place = input("Enter New Place: ").strip()
            course = input("Enter New Course: ").strip()

            if age and (not age.isdigit() or int(age) <= 0):
                print("Invalid Age!")
                return

            if name:
                s["name"] = name.title()

            if age:
                s["age"] = int(age)

            if place:
                s["place"] = place.title()

            if course:
                s["course"] = course.title()

            save_data()

            print("\nStudent Updated Successfully!")
            return

    print("Please Enter Correct Student ID!")



def delete_student():
    print("\n========== DELETE STUDENT ==========")

    sid = input("Enter Student ID: ").strip().upper()

    for s in students:
        if s["id"] == sid:

            print("\nStudent Found:", s["name"])

            confirm = input(
                "Are You Sure You Want To Delete? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                students.remove(s)
                save_data()
                print("\nStudent Deleted Successfully!")
            else:
                print("\nDelete Operation Cancelled!")

            return

    print("Please Enter Correct Student ID!")



def main():

    load_data()

    while True:

        print("\n======================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("======================================")

        print("\n1. INSERT STUDENT")
        print("2. UPDATE STUDENT")
        print("3. DELETE STUDENT")
        print("4. SELECT STUDENT DATA")
        print("5. DISPLAY ALL STUDENTS")
        print("6. EXIT")

        print("======================================")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            insert_student()

        elif choice == "2":
            update_student()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            select_student()

        elif choice == "5":
            display_students()

        elif choice == "6":
            print("\n======================================")
            print(" THANK YOU FOR USING STUDENT MANAGEMENT")
            print("======================================")
            print("Application Closed Successfully!")
            break

        else:
            print("\nInvalid Choice! Please Try Again!")


main()