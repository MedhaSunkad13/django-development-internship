from demoapp.models import Students
from django.db.models import F

rows = (Students.objects.all())
for row in rows:
     print(f"RegNo: {row.regno} Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}, Enrolled_on: {row.enrolled_on}")

# rows = (Students.objects.get(regno = 2))
# rows.age = 24
# rows.save() #Update the student instance
# print("Age is updated")

#Modifies all the rows in the table
Students.objects.update(age = 22)

#Updates the age of one student using queryset
Students.objects.filter(age__lte=22).update(age=23)

#Update the age of one student using F expression
Students.objects.filter(regno=6).update(age = F('age') + 1)

#Update name and email 
Students.objects.filter(regno=1).update(name = "Kavya", email = "kavya@example.com")