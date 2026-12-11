import pytest

from src.loan_evaluator import LoanApplication, LoanDecision, LoanEvaluator

pytestmark = pytest.mark.unit


class TestLoanEvaluatorCoverage:
    def test_should_reject_when_applicant_has_prior_bankruptcy(self) -> None:
        app = LoanApplication(
            credit_score=800,
            monthly_income=10000.0,
            monthly_debt=1000.0,
            requested_amount=20000.0,
            has_prior_bankruptcy=True,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.REJECTED

    def test_should_reject_when_credit_score_below_500(self) -> None:
        app = LoanApplication(
            credit_score=480,
            monthly_income=5000.0,
            monthly_debt=500.0,
            requested_amount=10000.0,
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.REJECTED

    def test_should_reject_when_monthly_income_is_zero_defaulting_dti_to_100_percent(self) -> None:
        app = LoanApplication(
            credit_score=720,
            monthly_income=0.0,
            monthly_debt=500.0,
            requested_amount=5000.0,
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.REJECTED

    def test_should_reject_when_debt_to_income_ratio_exceeds_fifty_percent(self) -> None:
        app = LoanApplication(
            credit_score=720,
            monthly_income=4000.0,
            monthly_debt=2200.0,  # DTI = 0.55 > 0.50
            requested_amount=10000.0,
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.REJECTED

    def test_should_approve_when_excellent_credit_and_low_dti(self) -> None:
        app = LoanApplication(
            credit_score=780,
            monthly_income=8000.0,
            monthly_debt=2000.0,  # DTI = 0.25 < 0.35
            requested_amount=50000.0,
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.APPROVED

    def test_should_require_manual_review_when_requested_amount_exceeds_annual_income(self) -> None:
        app = LoanApplication(
            credit_score=700,
            monthly_income=5000.0,
            monthly_debt=1800.0,  # DTI = 0.36 (fails first approve branch)
            requested_amount=70000.0,  # > 12 * 5000 = 60000
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.MANUAL_REVIEW

    def test_should_approve_when_good_credit_and_reasonable_requested_amount(self) -> None:
        app = LoanApplication(
            credit_score=680,
            monthly_income=5000.0,
            monthly_debt=2000.0,  # DTI = 0.40
            requested_amount=40000.0,  # <= 60000
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.APPROVED

    def test_should_require_manual_review_when_credit_score_is_moderate(self) -> None:
        app = LoanApplication(
            credit_score=580,  # 500 <= score < 650
            monthly_income=6000.0,
            monthly_debt=2000.0,  # DTI = 0.33
            requested_amount=30000.0,
            has_prior_bankruptcy=False,
        )
        assert LoanEvaluator.evaluate(app) == LoanDecision.MANUAL_REVIEW
