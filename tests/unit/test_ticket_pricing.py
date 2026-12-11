import pytest

from src.ticket_pricing import PassengerProfile, TicketPricingEngine

pytestmark = pytest.mark.unit


class TestTicketPricingEquivalenceClasses:
    @pytest.mark.parametrize(
        ("age", "has_student_status", "expected_price"),
        [
            pytest.param(3, False, 0.0, id="EP2-free-3"),
            pytest.param(12, False, 50.0, id="EP3-half-12"),
            pytest.param(22, True, 49.0, id="EP4-student-22"),
            pytest.param(22, False, 100.0, id="EP5-no-student-22"),
            pytest.param(45, False, 100.0, id="EP6-regular-45"),
            pytest.param(90, False, 40.0, id="EP7-senior-90"),
        ],
    )
    def test_should_return_expected_price_for_class_representatives(
        self, age: int, has_student_status: bool, expected_price: float
    ) -> None:
        # Arrange
        passenger = PassengerProfile(age=age, has_student_status=has_student_status)

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == expected_price

    @pytest.mark.parametrize("invalid_age", [-30, 150], ids=["EP1-negative", "EP8-too-old"])
    def test_should_reject_class_representatives_of_invalid_ages(self, invalid_age: int) -> None:
        # Arrange
        passenger = PassengerProfile(age=invalid_age)

        # Act & Assert
        with pytest.raises(ValueError, match="Age must be between"):
            TicketPricingEngine.calculate_price(passenger)


class TestTicketPricingBoundaries:
    @pytest.mark.parametrize(
        ("age", "has_student_status", "expected_price"),
        [
            pytest.param(0, False, 0.0, id="age-0-lower-bound-free"),
            pytest.param(6, False, 0.0, id="age-6-upper-bound-free"),
            pytest.param(7, False, 50.0, id="age-7-first-half-fare"),
            pytest.param(18, False, 50.0, id="age-18-last-half-fare"),
            pytest.param(19, True, 49.0, id="age-19-student"),
            pytest.param(19, False, 100.0, id="age-19-not-student"),
            pytest.param(26, True, 49.0, id="age-26-student"),
            pytest.param(26, False, 100.0, id="age-26-not-student"),
            pytest.param(27, False, 100.0, id="age-27-first-regular"),
            pytest.param(64, False, 100.0, id="age-64-last-regular"),
            pytest.param(65, False, 40.0, id="age-65-first-senior"),
            pytest.param(120, False, 40.0, id="age-120-upper-bound-senior"),
        ],
    )
    def test_should_return_expected_price_at_age_boundaries(
        self, age: int, has_student_status: bool, expected_price: float
    ) -> None:
        # Arrange
        passenger = PassengerProfile(age=age, has_student_status=has_student_status)

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == expected_price

    @pytest.mark.parametrize("invalid_age", [-1, 121])
    def test_should_reject_age_outside_valid_range(self, invalid_age: int) -> None:
        # Arrange
        passenger = PassengerProfile(age=invalid_age)

        # Act & Assert
        with pytest.raises(ValueError, match="Age must be between"):
            TicketPricingEngine.calculate_price(passenger)


class TestTicketPricingStudentStatus:
    @pytest.mark.parametrize(
        ("age", "expected_price"),
        [(7, 50.0), (18, 50.0), (27, 100.0), (64, 100.0), (65, 40.0)],
    )
    def test_should_ignore_student_status_outside_student_age_band(
        self, age: int, expected_price: float
    ) -> None:
        # Arrange
        passenger = PassengerProfile(age=age, has_student_status=True)

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == expected_price


class TestTicketPricingLargeFamilyCard:
    @pytest.mark.parametrize(
        ("age", "has_student_status", "expected_price"),
        [
            pytest.param(7, False, 45.0, id="half-fare-50-to-45"),
            pytest.param(19, True, 44.1, id="student-49-to-44.10"),
            pytest.param(19, False, 90.0, id="regular-100-to-90"),
            pytest.param(65, False, 36.0, id="senior-40-to-36"),
        ],
    )
    def test_should_apply_ten_percent_discount_to_non_zero_fares(
        self, age: int, has_student_status: bool, expected_price: float
    ) -> None:
        # Arrange
        passenger = PassengerProfile(
            age=age, has_student_status=has_student_status, has_large_family_card=True
        )

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == pytest.approx(expected_price, abs=0.001)

    def test_should_keep_free_ticket_free_for_card_holder(self) -> None:
        # Arrange
        passenger = PassengerProfile(age=6, has_large_family_card=True)

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == 0.0

    def test_should_round_discounted_price_to_two_decimal_places(self) -> None:
        # Arrange
        passenger = PassengerProfile(age=19, has_student_status=True, has_large_family_card=True)

        # Act
        price = TicketPricingEngine.calculate_price(passenger)

        # Assert
        assert price == 44.1
