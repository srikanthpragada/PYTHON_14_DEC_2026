data = [('it', 'Scott'), ('hr', 'Smith'), ('fi', 'Tom'), ('it', 'Henry'),
        ('fi', 'Andy')]

depts = {}

for dept, emp in data:
    emps = depts.get(dept, [])
    emps.append(emp)
    depts[dept] = emps

for dept, emps in depts.items():
    print(dept)
    for e in emps:
        print(' ' * 2, e)


