from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Customer, Loan
from .serializers import CustomerSerializer, LoanSerializer, LoanViewSerializer
from .utils import check_eligibility

@api_view(['POST'])
def register_customer(request):
    serializer = CustomerSerializer(data=request.data)
    if serializer.is_valid():
        salary = serializer.validated_data['monthly_salary']

        approved_limit = round((36 * salary) / 100000) * 100000

        customer = serializer.save(
            approved_limit=approved_limit
        )

        return Response(CustomerSerializer(customer).data, status=201)

    return Response(serializer.errors, status=400)

@api_view(['POST'])
def check_loan_eligibility(request):
    customer_id = request.data.get('customer_id')
    loan_amount = request.data.get('loan_amount')
    interest_rate = request.data.get('interest_rate')
    tenure = request.data.get('tenure')

    customer = Customer.objects.get(id=customer_id)

    eligible, result = check_eligibility(
        customer,
        loan_amount,
        interest_rate,
        tenure
    )

    if not eligible:
        return Response({
            "eligible": False,
            "reason": result
        })

    return Response({
        "eligible": True,
        "credit_score": result["credit_score"],
        "interest_rate": result["interest_rate"],
        "monthly_installment": result["monthly_installment"],
    })

@api_view(['POST'])
def create_loan(request):
    customer_id = request.data.get('customer_id')
    loan_amount = request.data.get('loan_amount')
    tenure = request.data.get('tenure')

    customer = Customer.objects.get(id=customer_id)

    eligible, result = check_eligibility(
        customer,
        loan_amount,
        None,
        tenure
    )

    if not eligible:
        return Response({
            "approved": False,
            "reason": result
        })

    loan = Loan.objects.create(
        customer=customer,
        loan_amount=loan_amount,
        interest_rate=result["interest_rate"],
        tenure=tenure,
        monthly_installment=result["monthly_installment"],
        approved=True,
        total_emis=tenure
    )

    return Response({
        "approved": True,
        "loan_id": loan.id,
        "credit_score": result["credit_score"],
        "interest_rate": result["interest_rate"],
        "monthly_installment": result["monthly_installment"],
    }, status=201)

from django.shortcuts import get_object_or_404

@api_view(['GET'])
def view_loan(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id)
    serializer = LoanViewSerializer(loan)
    return Response(serializer.data)


@api_view(['GET'])
def view_loans_by_customer(request, customer_id):
    loans = Loan.objects.filter(customer_id=customer_id)
    serializer = LoanViewSerializer(loans, many=True)
    return Response(serializer.data)
