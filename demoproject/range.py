from demoapp.models import Emp_sal

# rows = Emp_sal.objects.filter(empSal__range=(25000, 40000))
# for r in rows:
#     print(f"{r.empName} | {r.empNo} | {r.empDept} | {r.empSal}")

# rows = Emp_sal.objects.filter(empNo__range=(101, 112))
# for r in rows:
#     print(f"{r.empName} | {r.empNo} | {r.empDept} | {r.empSal}")

rows = Emp_sal.objects.filter(empName__range=("A", "N"))
for r in rows:
    print(f"{r.empName} | {r.empNo} | {r.empDept} | {r.empSal}")