#check whether student information is complete
def validate_student(student_id,student_name,department,year):
    if student_id =="":
        return "Please enter Student ID."
    elif student_name =="":
        return "Please enter the Full name"
    elif department == "":
        return "Please enter the Department."
    elif year == "":
        return "Please enter the year of study."
    elif not year.isdigit() or int(year) <=0:
        return "Year of study must be a positive whole number"
    else:
        return None
    