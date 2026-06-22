subjects = ["Python", "SQL", "Excel", "Tableau"]

print("Complete List:", subjects)

print("First Subject:", subjects[0])
print("Last Subject:", subjects[-1])

subjects.insert(1, "Power BI")
print("After Adding:", subjects)

subjects.remove("Excel")
print("After Deleting Excel:", subjects)

new_list = subjects.copy()
print("Copied List:", new_list)

new_list.sort()
print("Sorted List:", new_list)

print("Is Excel Present?", "Excel" in subjects)