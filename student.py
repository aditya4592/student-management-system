from mysql_connect import get_connection

def add_student():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        name = input("Enter student name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        age = int(input("Enter student age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

        course = input("Enter course: ").strip()

        if not course:
            print("Course cannot be empty!")
            return

        query = """
        INSERT INTO students (name, age, course)
        VALUES (%s, %s, %s)
        """

        values = (name, age, course)

        cursor.execute(query, values)
        connection.commit()

        print("Student added successfully!")

    except ValueError:
         print("Please enter a valid number for age!")

    finally:
        cursor.close()
        connection.close()

def view_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    for student in students:
        print(student)

    cursor.close()
    connection.close()

def search_student():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        student_id = int(input("Enter student ID: "))

        if student_id <= 0:
            print("ID must be greater than zero!")
            return

        query = "SELECT * FROM students WHERE id = %s"
        cursor.execute(query, (student_id,))

        student = cursor.fetchone()

        if student:
            print("Student found:", student)
        else:
            print("Student not found!")

    except ValueError:
         print("Please enter a valid student ID!")
    finally:
        cursor.close()
        connection.close()

def update_student():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        student_id = int(input("Enter student ID: "))

        if student_id <= 0:
            print("ID must be greater than zero!")
            return

        new_course = input("Enter new course: ").strip()

        if not new_course:
            print("Course cannot be empty!")
            return

        query = "UPDATE students SET course = %s WHERE id = %s"
        values = (new_course, student_id)

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student not found!")

    except ValueError:
         print("Please enter a valid student ID!")

    finally:
        cursor.close()
        connection.close()

def delete_student():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        student_id = int(input("Enter student ID: "))

        if student_id <= 0:
            print("ID must be greater than zero!")
            return

        query = "DELETE FROM students WHERE id = %s"

        cursor.execute(query, (student_id,))
        connection.commit()

        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    except ValueError:
         print("Please enter a valid student ID!")

    finally:
        cursor.close()
        connection.close()