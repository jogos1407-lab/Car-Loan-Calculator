import math

def get_float(prompt):
    """Safely get a float from the user."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_credit_score():
    """Safely get a valid credit score."""
    while True:
        try:
            score = int(input("Enter your credit score (300 - 850): "))
            if 300 <= score <= 850:
                return score
            else:
                print("Credit score must be between 300 and 850.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def adjust_interest_rate(base_rate, credit_score):
    """
    Adjust interest rate based on credit score.
    These are realistic ranges used by lenders.
    """

    if credit_score >= 760:
        return base_rate - 1.0     # Excellent credit
    elif credit_score >= 700:
        return base_rate - 0.5     # Good credit
    elif credit_score >= 640:
        return base_rate           # Average credit
    elif credit_score >= 580:
        return base_rate + 2.0     # Poor credit
    else:
        return base_rate + 4.0     # Very poor credit

def car_loan_calculator():
    print("\n=== CAR LOAN PAYMENT CALCULATOR ===\n")

    # User inputs
    loan_purpose = input("Enter the purpose of the loan (Example: Car Loan): ")
    loan_amount = get_float("Enter the loan amount (Example: 25000): ")
    base_interest_rate = get_float("Enter the base interest rate (Example: 5.5): ")
    credit_score = get_credit_score()
    loan_term_years = get_float("Enter the loan term in years: ")

    # Adjust interest rate based on credit score
    final_interest_rate = adjust_interest_rate(base_interest_rate, credit_score)

    # Convert values
    monthly_interest_rate = final_interest_rate / 1200
    number_of_payments = loan_term_years * 12

    # Monthly payment formula
    monthly_payment = loan_amount * (
        monthly_interest_rate * math.pow(1 + monthly_interest_rate, number_of_payments)
    ) / (math.pow(1 + monthly_interest_rate, number_of_payments) - 1)

    # Additional calculations
    yearly_payment = monthly_payment * 12
    biweekly_payment = yearly_payment / 26  # Correct bi-weekly formula

    # Output
    print("\n=== LOAN DETAILS ===")
    print(f"Loan Purpose: {loan_purpose}")
    print(f"Loan Amount: ${loan_amount:,.2f}")
    print(f"Base Interest Rate: {base_interest_rate}%")
    print(f"Credit Score: {credit_score}")
    print(f"Adjusted Interest Rate: {final_interest_rate:.2f}%")
    print(f"Loan Term: {loan_term_years} years")

    print("\n=== PAYMENT INFORMATION ===")
    print(f"Monthly Payment: ${monthly_payment:,.2f}")
    print(f"Yearly Payment: ${yearly_payment:,.2f}")
    print(f"Bi-Weekly Payment: ${biweekly_payment:,.2f}")

    print("\nThank you for using the Car Loan Calculator!")

def main():
    while True:
        car_loan_calculator()

        again = input("\nWould you like to calculate another loan? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nGoodbye! Have a great day.")
            break

# Run the program
main()
