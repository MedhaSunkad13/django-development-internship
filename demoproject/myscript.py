import os
import django
from demoapp.models import Students
# from demoapp.models import Employee, Students

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demoproject.settings')
django.setup()

#insert data into database
# Students.objects.create(regno=1, name='John Doe', age=20, email='john123@gmail.com', course="Java")
# Students.objects.create(regno=2, name='Tony Stark', age=21, email='tony21@gmail.com', course="Python")

#Fetch
# print(Students.objects.all())

#insert into employee db
# Employee.objects.create(empNo=101, empName='Kavya', empSal=50000)
# Employee.objects.create(empNo=102, empName="Isha", empSal=55000)

#Fetch
# print(Employee.objects.all())

# rows = (Employee.objects.all())
# for row in rows:
#     print(f"{row.empNo} {row.empName} {row.empSal}")

rows = (Students.objects.all())
for row in rows:
     print(f"RegNo: {row.regno} Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}, Enrolled_on: {row.enrolled_on}")