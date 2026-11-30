
import streamlit as st
import json
import os
import re

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

# OOP: BASE CLASS

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}"

# OOP: INHERITANCE


class Student(Person):

    def __init__(
        self, student_id, name, age, course,
        gender, email, marks, attendance
    ):
        super().__init__(name, age)

        self.student_id = student_id
        self.course = course
        self.gender = gender
        self.email = email
        self.marks = marks
        self.attendance = attendance

    # OOP: POLYMORPHISM
    def get_details(self):
        return (
            f"ID: {self.student_id} | "
            f"Name: {self.name} | "
            f"Age: {self.age} | "
            f"Course: {self.course} | "
            f"Marks: {self.marks}"
        )

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "gender": self.gender,
            "email": self.email,
            "marks": self.marks,
            "attendance": self.attendance
        }

# FILE HANDLING

FILE_NAME = "students.json"


def load_students():

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid student data format.")

        required_fields = [
            "student_id", "name", "age", "course", "email"
        ]

        for student in data:

            if not isinstance(student, dict):
                raise ValueError("Invalid student record.")

            for field in required_fields:
                if field not in student:
                    raise ValueError(
                        f"Student record is missing {field}."
                    )

            # Support records from older versions
            student.setdefault("gender", "Other")
            student.setdefault("marks", 0)
            student.setdefault("attendance", 75)

        return data

    except (json.JSONDecodeError, OSError, ValueError) as error:
        st.error(f"Unable to load student records: {error}")
        return []


def save_students(students):

    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        return True

    except OSError as error:
        st.error(f"Unable to save student records: {error}")
        return False

# INPUT VALIDATION

def validate_student(
    student_id, name, age, course,
    gender, email, marks, attendance
):

    student_id = student_id.strip()
    name = name.strip()
    course = course.strip()
    email = email.strip()

    if not student_id or not name or not course or not email:
        raise ValueError("All fields are required.")

    if not re.fullmatch(r"[A-Za-z0-9_-]+", student_id):
        raise ValueError(
            "Student ID can contain letters, numbers, _ and - only."
        )

    if not name.replace(" ", "").isalpha():
        raise ValueError(
            "Name must contain letters and spaces only."
        )

    if age < 16 or age > 100:
        raise ValueError("Age must be between 16 and 100.")

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Enter a valid email address.")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    if not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100.")

    return (
        student_id, name, age, course,
        gender, email, marks, attendance
    )

# LOAD STUDENT RECORDS

students = load_students()

# MAIN PAGE

st.title("🎓 Student Management System")

st.write(
    "Manage student details, marks, courses and attendance."
)

st.divider()

# DASHBOARD

total_students = len(students)

total_courses = len(
    set(student["course"] for student in students)
)

passed_students = sum(
    1 for student in students
    if int(student["marks"]) >= 40
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", total_students)
col2.metric("Available Courses", total_courses)
col3.metric("Passed Students", passed_students)

st.divider()

# NAVIGATION

menu = st.radio(
    "Select Operation",
    [
        "Home",
        "Add Student",
        "Update Student",
        "Delete Student",
        "Search Student",
        "View All Students"
    ],
    horizontal=True
)

st.divider()

# HOME

if menu == "Home":

    st.subheader("Welcome to Student Management System")

    st.info(
        "Select an operation above to manage student records."
    )

    st.subheader("Student Evaluation")

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input("Enter Student Name")

        study_hours = st.number_input(
            "Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=0.0,
            step=0.5
        )

    with col2:

        marks = st.number_input(
            "Enter Marks",
            min_value=0,
            max_value=100,
            value=0
        )

        attendance = st.slider(
            "Attendance Percentage",
            0,
            100,
            75
        )

    if st.button("Evaluate Student"):

        if not name.strip():
            st.warning("Please enter student name.")

        else:
            st.subheader("Student Information")

            st.write("Name:", name)
            st.write("Study Hours:", study_hours)
            st.write("Marks:", marks)
            st.write("Attendance:", attendance)

            if marks >= 40:
                st.success(f"{name} has passed.")
            else:
                st.error(f"{name} has failed.")

            if attendance >= 75:
                st.success("Attendance requirement satisfied.")
            else:
                st.warning(
                    "Attendance is below the required level."
                )

# ADD STUDENT

elif menu == "Add Student":

    st.subheader("Add New Student")

    with st.form("add_form"):

        col1, col2 = st.columns(2)

        with col1:

            student_id = st.text_input("Student ID")
            name = st.text_input("Student Name")

            age = st.number_input(
                "Age",
                min_value=16,
                max_value=100,
                value=18
            )

            course = st.selectbox(
                "Select Course",
                ["BCA", "B.Tech", "MCA", "MBA", "B.Sc"]
            )

        with col2:

            gender = st.radio(
                "Select Gender",
                ["Male", "Female", "Other"]
            )

            email = st.text_input("Email")

            marks = st.slider(
                "Marks",
                0,
                100,
                50
            )

            attendance = st.slider(
                "Attendance",
                0,
                100,
                75
            )

        agree = st.checkbox(
            "I confirm that the details are correct."
        )

        submitted = st.form_submit_button("Add Student")

    if submitted:

        try:

            if not agree:
                raise ValueError(
                    "Please confirm the student details."
                )

            (
                student_id, name, age, course,
                gender, email, marks, attendance
            ) = validate_student(
                student_id, name, age, course,
                gender, email, marks, attendance
            )

            if any(
                student["student_id"].lower() == student_id.lower()
                for student in students
            ):
                raise ValueError("Student ID already exists.")

            new_student = Student(
                student_id, name, age, course,
                gender, email, marks, attendance
            )

            students.append(new_student.to_dict())

            if save_students(students):
                st.success("Student added successfully!")
                st.rerun()

        except ValueError as error:
            st.error(str(error))

# UPDATE STUDENT

elif menu == "Update Student":

    st.subheader("Update Student Details")

    if not students:
        st.warning("No student records available.")

    else:

        student_ids = [
            student["student_id"] for student in students
        ]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        student = next(
            student for student in students
            if student["student_id"] == selected_id
        )

        courses = ["BCA", "B.Tech", "MCA", "MBA", "B.Sc"]

        if student["course"] not in courses:
            courses.append(student["course"])

        genders = ["Male", "Female", "Other"]

        if student["gender"] not in genders:
            genders.append(student["gender"])

        with st.form("update_form"):

            col1, col2 = st.columns(2)

            with col1:

                name = st.text_input(
                    "Student Name",
                    value=student["name"]
                )

                age = st.number_input(
                    "Age",
                    min_value=16,
                    max_value=100,
                    value=int(student["age"])
                )

                course = st.selectbox(
                    "Select Course",
                    courses,
                    index=courses.index(student["course"])
                )

                gender = st.radio(
                    "Select Gender",
                    genders,
                    index=genders.index(student["gender"])
                )

            with col2:

                email = st.text_input(
                    "Email",
                    value=student["email"]
                )

                marks = st.slider(
                    "Marks",
                    0,
                    100,
                    int(student["marks"])
                )

                attendance = st.slider(
                    "Attendance",
                    0,
                    100,
                    int(student["attendance"])
                )

            submitted = st.form_submit_button("Update Student")

        if submitted:

            try:

                (
                    selected_id, name, age, course,
                    gender, email, marks, attendance
                ) = validate_student(
                    selected_id, name, age, course,
                    gender, email, marks, attendance
                )

                updated_student = Student(
                    selected_id, name, age, course,
                    gender, email, marks, attendance
                )

                for i, current_student in enumerate(students):

                    if current_student["student_id"] == selected_id:
                        students[i] = updated_student.to_dict()
                        break

                if save_students(students):
                    st.success("Student updated successfully!")
                    st.rerun()

            except ValueError as error:
                st.error(str(error))

# DELETE STUDENT

elif menu == "Delete Student":

    st.subheader("Delete Student Record")

    if not students:
        st.warning("No student records available.")

    else:

        student_ids = [
            student["student_id"] for student in students
        ]

        selected_id = st.selectbox(
            "Select Student ID to Delete",
            student_ids
        )

        student = next(
            student for student in students
            if student["student_id"] == selected_id
        )

        st.warning(
            f"You are about to delete "
            f"{student['name']} ({selected_id})."
        )

        if st.button("Delete Student"):

            students = [
                student for student in students
                if student["student_id"] != selected_id
            ]

            if save_students(students):
                st.success("Student deleted successfully!")
                st.rerun()

# SEARCH STUDENT

elif menu == "Search Student":

    st.subheader("Search Student Records")

    search_type = st.selectbox(
        "Search By",
        ["Student ID", "Name", "Course"]
    )

    search_value = st.text_input("Enter Search Value")

    if st.button("Search Student"):

        if not search_value.strip():
            st.warning("Please enter a search value.")

        else:

            search_value = search_value.strip().lower()

            if search_type == "Student ID":

                results = [
                    student for student in students
                    if student["student_id"].lower() == search_value
                ]

            elif search_type == "Name":

                results = [
                    student for student in students
                    if search_value in student["name"].lower()
                ]

            else:

                results = [
                    student for student in students
                    if search_value in student["course"].lower()
                ]

            if results:

                st.success(
                    f"Found {len(results)} student(s)."
                )

                st.dataframe(
                    results,
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.warning("No matching student records found.")

# VIEW ALL STUDENTS

elif menu == "View All Students":

    st.subheader("All Student Records")

    if students:

        st.dataframe(
            students,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Student Records",
            data=json.dumps(students, indent=4),
            file_name="students.json",
            mime="application/json"
        )

    else:
        st.info("No student records available.")
