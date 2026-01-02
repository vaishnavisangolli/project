import sys

def calculate_attendance_percentage(attended, total):
    if total == 0:
        return 0
    return (attended / total) * 100


def attendance_eligibility(percentage):
    if percentage >= 75:
        return "Eligible for Exam"
    elif percentage >= 60:
        return "Condonation Required"
    else:
        return "Not Eligible"


if __name__ == "__main__":

    script_name = sys.argv[0]

    # Check if arguments are provided
    if len(sys.argv) == 5:
        student_name = sys.argv[1]
        department = sys.argv[2]
        classes_attended = int(sys.argv[3])
        total_classes = int(sys.argv[4])
        print("User provided attendance details:")
    else:
        # Default values (useful for Jenkins)
        student_name = "Shreya"
        department = "Computer Science"
        classes_attended = 45
        total_classes = 60
        print("No input given - using default values:")

    attendance_percentage = calculate_attendance_percentage(
        classes_attended, total_classes
    )

    status = attendance_eligibility(attendance_percentage)

    print("\n========== Student Attendance Report ==========")
    print("Script Name:", script_name)
    print("Student Name:", student_name)
    print("Department:", department)
    print("Classes Attended:", classes_attended)
    print("Total Classes:", total_classes)
    print("Attendance Percentage:", round(attendance_percentage, 2), "%")
    print("Attendance Status:", status)