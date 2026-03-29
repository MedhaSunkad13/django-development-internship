from demoapp.models import Emp_sal

sz = int(input("Enter the number of rows: "))
try: 
    for i in range(sz):
        no = int(input("Enter empNo: "))
        name = input("Enter emp name: ")
        dept = input("Enter Dept: ")
        sal = float(input("Enter salary: "))

        Emp_sal.objects.create(
            empNo = no,
            empName = name,
            empDept = dept,
            empSal = sal
        )
except:
    print("Duplicate employee no")