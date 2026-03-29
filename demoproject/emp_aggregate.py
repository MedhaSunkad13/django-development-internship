from demoapp.models import Emp_sal
from django.db.models import Avg, Min, Max, Sum, Count

#Average salary of employees
avg_salary = Emp_sal.objects.aggregate(Avg('empSal'))
print(f"Average Salary: {avg_salary['empSal__avg']}")

#Maximum salary of employees
max_salary = Emp_sal.objects.aggregate(Max('empSal'))
print(f"Max Salary: {max_salary['empSal__max']}")

#Minimum salary of employees
min_salary = Emp_sal.objects.aggregate(Min('empSal'))
print(f"Max Salary: {min_salary['empSal__min']}")

#Total salary of employees
tot_sal = Emp_sal.objects.aggregate(Sum('empSal'))
print(f"Total Salary: {tot_sal['empSal__sum']}")

#count of employees
cnt_emp = Emp_sal.objects.aggregate(Count('empNo'))
print(f"Total Employees: {cnt_emp['empNo__count']}")

#Average salary by dept
avg_salary_by_dept = Emp_sal.objects.values('empDept').annotate(avg_salary=Avg('empSal'))
print("*" * 30)
print("Average Salary by Department: ")
print("*" * 30)
for empDept in avg_salary_by_dept:
    print(f"Department: {empDept['empDept']}, Average_salary: {empDept['avg_salary']}")