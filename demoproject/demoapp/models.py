from django.db import models

# Create your models here.
class Students(models.Model):
    regno = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.CharField(max_length=20)
    enrolled_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    
#  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

class Employee(models.Model):
    empNo = models.IntegerField(primary_key=True)
    empName = models.CharField(max_length=20)
    empSal = models.FloatField()

    def __str__(self):
        return self.empName

class Emp_sal(models.Model):
    empNo = models.IntegerField(primary_key=True)
    empName = models.CharField(max_length=20)
    empDept = models.CharField(max_length=20)
    empSal = models.FloatField()

    def __str__(self):
        return self.empName

class Author(models.Model):
    authorName = models.CharField(max_length=50, primary_key=True)
    country = models.CharField(max_length=50)

    def __str__(self):
        print(f"{self.authorName} | {self.country}")

class Book(models.Model):
    bookName = models.CharField(max_length=50, primary_key=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    price = models.FloatField()
    pubYear = models.IntegerField()

    def __str__(self):
        print(f"{self.bookName} | {self.author} | {self.price}")

class Customer(models.Model):
    customerName = models.CharField(max_length=20, primary_key=True)
    email = models.EmailField(unique=True)
    phoneNo = models.CharField(max_length=15)

    def __str__(self):
        print(f"{self.customerName} {self.email} {self.phoneNo}")

class Sale(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    sale_data = models.DateField(auto_now_add=True)

    def __str__(self):
        print(f"{self.book.bookName} {self.sale_data}")

class Ocustomer(models.Model):
    custName = models.CharField(max_length=20, primary_key=True)
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.custName}"

class Order(models.Model):
    #Use autofield if you want django to take order id automatically
    order_id = models.IntegerField(primary_key=True)
    order_date = models.DateField(null=True, blank=True)
    amount = models.IntegerField()
    customer_name = models.ForeignKey(Ocustomer, on_delete=models.CASCADE) 

    def __str__(self):
        return f"{self.order_id} {self.order_date} {self.amount} {str(self.customer_name)}"

class Payment(models.Model):
    payment_date = models.DateField(null=True, blank=True)
    mode = models.CharField(max_length=10)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    customers_name = models.ForeignKey(Ocustomer, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.payment_date} {self.mode} {self.order} {self.customers_name}"

