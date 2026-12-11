from dataclasses import dataclass
from enum import Enum


class LoanDecision(Enum):
    APPROVED = "Approved"
    REJECTED = "Rejected"
    MANUAL_REVIEW = "ManualReview"


@dataclass
class LoanApplication:
    credit_score: int
    monthly_income: float
    monthly_debt: float
    requested_amount: float
    has_prior_bankruptcy: bool = False


class LoanEvaluator:
    @staticmethod
    def evaluate(app: LoanApplication) -> LoanDecision:
        if app.has_prior_bankruptcy:
            return LoanDecision.REJECTED
        if app.credit_score < 500:
            return LoanDecision.REJECTED

        dti = (app.monthly_debt / app.monthly_income) if app.monthly_income > 0 else 1.0
        if dti > 0.50:
            return LoanDecision.REJECTED

        if app.credit_score >= 750 and dti < 0.35:
            return LoanDecision.APPROVED
        if app.requested_amount > app.monthly_income * 12.0:
            return LoanDecision.MANUAL_REVIEW
        if app.credit_score >= 650:
            return LoanDecision.APPROVED

        return LoanDecision.MANUAL_REVIEW
