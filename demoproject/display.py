from demoapp.models import Students
from django.db.models import F, Q

rows = (Students.objects.all())
for row in rows:
     print(f"RegNo: {row.regno} Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}, Enrolled_on: {row.enrolled_on}")

#Using Q objects to filter students with regno greater than 5 and course as AI
print("\nStudents with regno greater than 5 and course as AI:")
rows = Students.objects.filter(Q(regno__gt=5) & Q(course = "AI"))
for row in rows:
     print(f"RegNo: {row.regno} Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}, Enrolled_on: {row.enrolled_on}")