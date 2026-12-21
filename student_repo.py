import mysql.connector
import os


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.environ["MYSQL_PASSWORD"],
        database="student_db"
    )


def get_students():
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM students"
    cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "Success": True,
        "message": "Students Fetched Successfully",
        "data": students
    }
def insert_student(student):
    connection = get_connection()
    cursor = connection.cursor()

    query = "INSERT INTO students (name, course, fee) VALUES (%s, %s, %s)"

    cursor.execute(query, (student.name, student.course, student.fee))

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "Success": True,
        "message": "Student Inserted Successfully"
    }

def update_student(id, student):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
            UPDATE students
            SET name = %s, email = %s, course = %s, fee = %s
            WHERE id = %s \
            """

    cursor.execute(query, (
        student.name,
        student.email,
        student.course,
        student.fee,
        id
    ))

    connection.commit()
    cursor.close()
    connection.close()

    return {
        "success": True,
        "message": "Student updated successfully"
    }

def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    deleted_rows = cursor.rowcount

    connection.commit()
    cursor.close()
    connection.close()

    if deleted_rows == 0:
        return {
            "success": False,
            "message": "Student not found"
        }

    return {
        "success": True,
        "message": "Student deleted successfully"
    }