from demoapp.models import Students

count = int(input("Enter the number of students: "))

for i in range(count):
    try:
        r = int(input("Enter reg no.: "))
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        email = input("Enter email: ")
        course = input("Enter course: ")

        Students.objects.create(
            regno=r,
            name=name,
            age=age,
            email=email,
            course=course
        )

    except:
        print("Duplicate reg no")

# rows = Students.objects.get(regno=1)
# print(f"Name: {rows.name}, Age: {rows.age}, Email: {rows.email}, Course: {rows.course}")

# rows = Students.objects.filter(course="Java Fullstack")
# for row in rows:
#     print(f"Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}")

# rows = Students.objects.exclude(course="Java")
# for row in rows:
#     print(f"Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}")

rows = Students.objects.exclude(course="Java")
# for row in rows:
#     print(f"Name: {row.name}, Age: {row.age}, Email: {row.email}, Course: {row.course}")
