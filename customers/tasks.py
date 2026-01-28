from celery import shared_task
from openpyxl import load_workbook
from .models import Customer, Loan


@shared_task
def load_excel_data():
    load_customers()
    load_loans()
    return "Excel data loaded"


def load_customers():
    wb = load_workbook("customer_data.xlsx")
    sheet = wb.active

    for row in sheet.iter_rows(min_row=2, values_only=True):
        (
            customer_id,
            first_name,
            last_name,
            age,
            phone_number,
            monthly_salary,
            approved_limit,
        ) = row

        Customer.objects.update_or_create(
            id=customer_id,
            defaults={
                "first_name": first_name,
                "last_name": last_name,
                "age": age,
                "phone_number": phone_number,
                "monthly_salary": monthly_salary,
                "approved_limit": approved_limit,
            },
        )


def load_loans():
    wb = load_workbook("loan_data.xlsx")
    sheet = wb.active

    for row in sheet.iter_rows(min_row=2, values_only=True):
        (
            loan_id,
            customer_id,
            loan_amount,
            tenure,
            interest_rate,
            monthly_installment,
            emis_paid_on_time,
            total_emis,
        ) = row

        customer = Customer.objects.get(id=customer_id)

        Loan.objects.update_or_create(
            id=loan_id,
            defaults={
                "customer": customer,
                "loan_amount": loan_amount,
                "tenure": tenure,
                "interest_rate": interest_rate,
                "monthly_installment": monthly_installment,
                "emis_paid_on_time": emis_paid_on_time,
                "total_emis": total_emis,
                "approved": True,
            },
        )
