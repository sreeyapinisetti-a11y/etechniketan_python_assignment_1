student_name = input("Enter student name: ")
age = int(input("Enter age: "))
city = input("Enter city: ")
course_name = input("Enter course name: ")

sub1 = float(input("Enter marks in Subject 1: "))
sub2 = float(input("Enter marks in Subject 2: "))
sub3 = float(input("Enter marks in Subject 3: "))

total = sub1 + sub2 + sub3
percentage = total / 3

print("Student Name:", student_name)
print("Age:", age)
print("City:", city)
print("Course Name:", course_name)
print("Percentage:", percentage)