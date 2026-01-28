from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    monthly_salary = models.IntegerField()
    phone_number = models.CharField(max_length=15, unique=True)
    approved_limit = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
class Loan(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='loans'
    )
    loan_amount = models.IntegerField()
    interest_rate = models.FloatField()
    tenure = models.IntegerField(help_text="Tenure in months")
    monthly_installment = models.FloatField()
    approved = models.BooleanField(default=False)
    emis_paid_on_time = models.IntegerField(default=0)
    total_emis = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Loan {self.id} - {self.customer.first_name}"
