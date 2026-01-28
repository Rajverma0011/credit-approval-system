def calculate_emi(principal, annual_rate, tenure_months):
    r = (annual_rate / 100) / 12
    n = tenure_months
    if r == 0:
        return principal / n
    emi = principal * r * (1 + r) ** n / ((1 + r) ** n - 1)
    return round(emi, 2)


def calculate_credit_score(customer):
    loans = customer.loans.all()

    if not loans.exists():
        return 100

    score = 100
    total_loan_amount = 0
    total_emis = 0
    emis_paid = 0

    for loan in loans:
        total_loan_amount += loan.loan_amount
        total_emis += loan.total_emis
        emis_paid += loan.emis_paid_on_time

    if total_loan_amount > customer.approved_limit:
        return 0

    if total_emis > 0:
        on_time_ratio = emis_paid / total_emis
        score -= int((1 - on_time_ratio) * 50)

    if loans.count() > 5:
        score -= 20

    return max(score, 0)


def get_corrected_interest_rate(credit_score):
    if credit_score >= 80:
        return 10
    elif credit_score >= 60:
        return 12
    elif credit_score >= 40:
        return 15
    else:
        return None


def check_eligibility(customer, loan_amount, interest_rate, tenure):
    # basic checks
    if customer.age < 21:
        return False, "Age below 21"

    if customer.monthly_salary < 25000:
        return False, "Salary too low"

    # credit score
    credit_score = calculate_credit_score(customer)

    corrected_rate = get_corrected_interest_rate(credit_score)
    if corrected_rate is None:
        return False, "Low credit score"

    # EMI calculation
    emi = calculate_emi(loan_amount, corrected_rate, tenure)

    if emi > 0.5 * customer.monthly_salary:
        return False, "EMI exceeds 50% of salary"

    return True, {
        "credit_score": credit_score,
        "interest_rate": corrected_rate,
        "monthly_installment": emi,
    }
