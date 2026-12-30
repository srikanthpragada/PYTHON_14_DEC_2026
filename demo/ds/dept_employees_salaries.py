data = [('it', 'Scott', 90000), ('hr', 'Smith', 60000), ('fi', 'Tom', 45000),
        ('it', 'Henry', 85000), ('fi', 'Andy', 65000)]

depts = {}

for dept, emp, salary in data:
    emps, total = depts.get(dept, ([], 0))
    emps.append(emp)
    total += salary
    depts[dept] = (emps, total)

print(depts)
