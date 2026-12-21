import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000/api"

st.set_page_config(page_title="Student Management", layout="wide")
st.title("Student Management System")

menu = st.sidebar.selectbox(
    "Select operation",
    ["View Students", "Add Student", "Update Student", "Delete Student"]
)


def call_api(method, path, data=None):
    try:
        response = requests.request(
            method, BASE_URL + path, json=data, timeout=10
        )
    except requests.RequestException:
        st.error("Cannot connect to FastAPI. Start your backend on port 8000.")
        return None

    try:
        result = response.json()
    except ValueError:
        st.error(f"API returned HTTP {response.status_code}: {response.text}")
        return None

    if not response.ok:
        st.error(f"API error: HTTP {response.status_code}")
        st.write(result)
        return None

    if isinstance(result, dict) and (
            result.get("success") is False or result.get("Success") is False
    ):
        st.error(result.get("message", "Operation failed."))
        return None

    return result


def student_inputs():
    name = st.text_input("Name", max_chars=15)
    email = st.text_input("Email")
    course = st.text_input("Course", max_chars=15)
    fee = st.number_input("Fee", min_value=0.01, value=5000.0)

    return {
        "name": name,
        "email": email,
        "course": course,
        "fee": fee
    }


def show_result(result):
    if result is not None:
        message = result.get("message", "Operation successful.") if isinstance(result, dict) else "Operation successful."
        st.success(message)


# GET REQUEST
if menu == "View Students":

    st.subheader("All Students")
    st.button("Refresh")

    result = call_api("GET", "/students")

    if result is not None:
        students = result.get("data", []) if isinstance(result, dict) else result

        if isinstance(students, list):
            rows = [
                dict(zip(["id", "name", "email", "course", "fee"], row))
                if isinstance(row, (list, tuple)) and len(row) == 5
                else row
                for row in students
            ]

            st.metric("Total Students", len(rows))

            if rows:
                st.dataframe(rows, hide_index=True)
            else:
                st.info("No students found.")
        else:
            st.write(students)


# POST REQUEST
elif menu == "Add Student":

    st.subheader("Add Student")

    with st.form("add_form"):
        student = student_inputs()
        submitted = st.form_submit_button("Add Student")

    if submitted:
        show_result(
            call_api("POST", "/students", student)
        )


# PUT REQUEST
elif menu == "Update Student":

    st.subheader("Update Student")

    with st.form("update_form"):
        student_id = st.number_input("Student ID", min_value=1, step=1)
        student = student_inputs()
        submitted = st.form_submit_button("Update Student")

    if submitted:
        show_result(
            call_api("PUT", f"/students/{student_id}/update", student)
        )


# DELETE REQUEST
elif menu == "Delete Student":

    st.subheader("Delete Student")

    with st.form("delete_form"):
        student_id = st.number_input("Student ID", min_value=1, step=1)
        confirm = st.checkbox("I confirm that I want to delete this student.")
        submitted = st.form_submit_button("Delete Student")

    if submitted:
        if confirm:
            show_result(
                call_api("DELETE", f"/student/{student_id}/delete")
            )
        else:
            st.warning("Please confirm the deletion first.")