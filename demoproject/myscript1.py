from demoapp.models import Students

rows = (Students.objects.all())
for row in rows:
    print(f"RegNo: {row.regno} Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}")

rows = (Students.objects.filter(age = 23))
try:
    for row in rows:
        print(f"Student {row.name} was deleted")
        row.delete() #Delete the student instance
except:
    print(f"No students with age 23 found")