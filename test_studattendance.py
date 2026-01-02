from student_attendance import calculate_attendance, attendance_status

def test_calculate_attendance():
    attended = 45
    total = 60
    assert calculate_attendance(attended, total) == 75

def test_calculate_attendance_zero_total():
    attended = 10
    total = 0
    assert calculate_attendance(attended, total) == 0

def test_eligible_attendance():
    percentage = 80
    assert attendance_status(percentage) == "Eligible"

def test_conditional_attendance():
    percentage = 65
    assert attendance_status(percentage) == "Conditionally Eligible"

def test_not_eligible_attendance():
    percentage = 50
    assert attendance_status(percentage) == "Not Eligible"