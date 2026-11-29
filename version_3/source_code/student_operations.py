"""Functions used by the Student Record Management System."""

def add_student(students, student):
    """Add one student after validating the record."""
    roll = str(student.get("roll_number", "")).strip()
    if not roll:
        raise ValueError("Roll number cannot be empty.")
    if roll in students:
        raise ValueError("A student with this roll number already exists.")
    if not student.get("name", "").strip():
        raise ValueError("Student name cannot be empty.")
    for mark in student.get("marks", {}).values():
        if not 0 <= float(mark) <= 100:
            raise ValueError("Marks must be between 0 and 100.")
    for value in student.get("attendance", {}).values():
        if not 0 <= float(value) <= 100:
            raise ValueError("Attendance must be between 0 and 100.")
    student["roll_number"] = roll
    students[roll] = student
    return True

def search_student(students, roll_number):
    """Return a student record or None."""
    return students.get(str(roll_number).strip())

def update_student(students, roll_number, field, value):
    """Update name, department, email or address."""
    student = search_student(students, roll_number)
    if student is None:
        raise KeyError("Student record not found.")
    if field not in ("name", "department", "email", "address"):
        raise ValueError("Choose name, department, email or address.")
    if not str(value).strip():
        raise ValueError("New value cannot be empty.")
    student[field] = str(value).strip()
    return True

def delete_student(students, roll_number):
    """Delete a record; return False when it is absent."""
    roll = str(roll_number).strip()
    if roll not in students:
        return False
    del students[roll]
    return True

def calculate_average(student):
    """Calculate average marks, returning zero when marks are absent."""
    marks = list(student.get("marks", {}).values())
    return sum(marks) / len(marks) if marks else 0.0

def calculate_grade(average):
    """Grade scheme: A+ 90+, A 80+, B 70+, C 60+, D 50+, otherwise F."""
    if not 0 <= float(average) <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90: return "A+"
    if average >= 80: return "A"
    if average >= 70: return "B"
    if average >= 60: return "C"
    if average >= 50: return "D"
    return "F"

def calculate_attendance(student):
    """Calculate average attendance across the recorded subjects."""
    values = list(student.get("attendance", {}).values())
    return sum(values) / len(values) if values else 0.0

def generate_report(student):
    """Return a readable academic report card."""
    average = calculate_average(student)
    lines = [
        "STUDENT ACADEMIC REPORT", "-----------------------",
        f"Roll Number: {student.get('roll_number', '')}",
        f"Registration Number: {student.get('registration_number', '')}",
        f"Name: {student.get('name', '')}",
        f"Department: {student.get('department', '')}", "",
        "Subject-wise Performance:"
    ]
    marks = student.get("marks", {})
    attendance = student.get("attendance", {})
    if not marks:
        lines.append("No marks have been entered.")
    for subject, mark in marks.items():
        lines.append(f"{subject}: {mark}/100 | Attendance: {attendance.get(subject, 0)}%")
    lines.extend(["", f"Average Marks: {average:.2f}",
                  f"Grade: {calculate_grade(average)}",
                  f"Average Attendance: {calculate_attendance(student):.2f}%"])
    return "\n".join(lines)
