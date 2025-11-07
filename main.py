# Student Grades Calculator

from pyscript import display, window

def calculate_gwa():
    document = window.document
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    # Grades 
    subjects = ["science", "math", "filipino", "english", "ss", "ict", "tle", "peh", "cat", "MA"]
    grades = []

    for subj in subjects:
        value = document.getElementById(subj).value
        try:
            grade = float(value)
            grades.append(grade)
        except:
            pass  

    # If no grades entered
    if len(grades) == 0:
        document.getElementById("results").innerHTML = "<b>Please enter valid grades!</b>"
        return

    # average
    gwa = sum(grades) / len(grades)

    # remark
    if gwa >= 90:
        remark = "Excellent!"
    elif gwa >= 80:
        remark = "Very Good!"
    elif gwa >= 75:
        remark = "Passed"
    else:
        remark = "Failed"

    # results
    output = f"""
        <b>Student:</b> {fname} {lname}<br>
        <b>General Weighted Average:</b> {gwa:.2f}<br>
        <b>Remark:</b> {remark}
    """

    document.getElementById("results").innerHTML = output


# Message
display("Here's your grades!")


window.calculate_gwa = calculate_gwa

