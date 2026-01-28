from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'age',
        'monthly_salary',
        'phone_number',
    )
from .models import Customer, Loan

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'loan_amount',
        'interest_rate',
        'tenure',
        'approved',
    )
