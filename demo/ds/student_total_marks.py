data = [ (4, 85), (1, 80), (2, 56), (1, 78), (3, 50), (2, 90)]

students = {}

for rollno, marks  in data:
    total = students.get(rollno, 0)
    students[rollno] = total + marks

print(sorted(students.items()))




