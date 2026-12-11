from dataclasses import dataclass


@dataclass
class PassengerProfile:
    age: int
    has_student_status: bool = False
    has_large_family_card: bool = False


class TicketPricingEngine:
    BASE_FARE: float = 100.0

    MIN_AGE: int = 0
    MAX_AGE: int = 120
    FREE_MAX_AGE: int = 6
    HALF_FARE_MAX_AGE: int = 18
    STUDENT_MAX_AGE: int = 26
    ADULT_MAX_AGE: int = 64

    HALF_FARE: float = 50.0
    STUDENT_FARE: float = 49.0
    SENIOR_FARE: float = 40.0
    LARGE_FAMILY_DISCOUNT: float = 0.10

    @staticmethod
    def calculate_price(passenger: PassengerProfile) -> float:
        age = passenger.age
        if age < TicketPricingEngine.MIN_AGE or age > TicketPricingEngine.MAX_AGE:
            raise ValueError(
                f"Age must be between {TicketPricingEngine.MIN_AGE} and "
                f"{TicketPricingEngine.MAX_AGE}, got {age}"
            )

        if age <= TicketPricingEngine.FREE_MAX_AGE:
            price = 0.0
        elif age <= TicketPricingEngine.HALF_FARE_MAX_AGE:
            price = TicketPricingEngine.HALF_FARE
        elif age <= TicketPricingEngine.STUDENT_MAX_AGE:
            if passenger.has_student_status:
                price = TicketPricingEngine.STUDENT_FARE
            else:
                price = TicketPricingEngine.BASE_FARE
        elif age <= TicketPricingEngine.ADULT_MAX_AGE:
            price = TicketPricingEngine.BASE_FARE
        else:
            price = TicketPricingEngine.SENIOR_FARE

        if passenger.has_large_family_card and price > 0.0:
            price = price * (1.0 - TicketPricingEngine.LARGE_FAMILY_DISCOUNT)

        return round(price, 2)
