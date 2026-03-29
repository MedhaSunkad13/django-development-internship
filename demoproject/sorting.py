from demoapp.models import Emp_sal

#ascending order by salary
employees = Emp_sal.objects.order_by('empSal')
for emp in employees:
    print(emp.empNo, emp.empName, emp.empDept, emp.empSal)

print("-" * 30)
# "descending order"
employees = Emp_sal.objects.order_by('-empSal')
for emp in employees:
    print(emp.empNo, emp.empName, emp.empDept, emp.empSal)

#Sort by department and then by salary in ascending order
print("-" * 30)
employees_dept_salary = Emp_sal.objects.order_by('empDept', 'empSal')
for emp in employees_dept_salary:
    print(emp.empNo, emp.empName, emp.empDept, emp.empSal)