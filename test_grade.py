from grade import get_student_details
def test_student_name():
    student = get_student_details(
        "Sanvi", "01FE25ICA023", "KLE Tech", "Hubballi"
    )
    assert student["name"] == "Sanvi"
def test_student_usn():
    student = get_student_details(
        "Sanvi", "01FE25ICA023", "KLE Tech", "Hubballi"
    )
    assert student["usn"] == "01FE25ICA023"
def test_college_name():
    student = get_student_details(
        "Sanvi", "01FE25ICA023", "KLE Tech", "Hubballi"
    )
    assert student["college"] == "KLE Tech"
def test_student_city():
    student = get_student_details(
        "Sanvi", "01FE25ICA023", "KLE Tech", "Hubballi"
    )
    assert student["city"] == "Hubballi"
