from demoapp.models import Emp_sal
from django.db.models import F, Q

# print(Emp_sal.objects.all())

rows = Emp_sal.objects.all()
for r in rows:
    print(f"EmpNo: {r.empNo}, Name: {r.empName}, Department: {r.empDept} Salary: {r.empSal} ")

#update salary by 1000
#Modifies all the rows in the table
# Emp_sal.objects.update(empSal = F('empSal') + 1000)

#Salary is below 10000
# rows = Emp_sal.objects.filter(empSal__lt=20000)
# print("Employees with salary below 10K")
# for r in rows:
    # print(f"EmpNo: {r.empNo}, Name: {r.empName}, Department: {r.empDept} Salary: {r.empSal} ")

# print("\n Employees who belong to IT and sales Department")
# rows = Emp_sal.objects.filter(Q(empDept="IT") | Q(empDept="Sales"))
# for r in rows:
    # print(f"EmpNo: {r.empNo}, Name: {r.empName}, Department: {r.empDept} Salary: {r.empSal} ")

print("\n Employees who belong to IT and finance Department with salary below 20K")
rows = Emp_sal.objects.filter(Q(empDept="IT") | Q(empDept="Finance") & Q(empSal__lte=20000))
for r in rows:
    print(f"EmpNo: {r.empNo} | Name: {r.empName} | Department: {r.empDept} | Salary: {r.empSal} ")