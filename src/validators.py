from enum import Enum


class Gender(Enum):
    FEMALE = "Female"
    MALE = "Male"


class CitizenIdValidator:
    @staticmethod
    def is_valid_pesel(pesel: str) -> bool:
        if not isinstance(pesel, str) or len(pesel) != 11 or not pesel.isdigit():
            return False

        weights = (1, 3, 7, 9, 1, 3, 7, 9, 1, 3)
        checksum = sum(int(pesel[i]) * weights[i] for i in range(10))
        control_digit = (10 - (checksum % 10)) % 10

        return control_digit == int(pesel[10])

    @staticmethod
    def is_valid_nip(nip: str) -> bool:
        if not isinstance(nip, str) or len(nip) != 10 or not nip.isdigit():
            return False

        weights = (6, 5, 7, 2, 3, 4, 5, 6, 7)
        checksum = sum(int(nip[i]) * weights[i] for i in range(9))
        remainder = checksum % 11

        if remainder == 10:
            return False  # Remainder 10 is invalid in Polish NIP rules

        return remainder == int(nip[9])

    @staticmethod
    def extract_pesel_gender(pesel: str) -> Gender:
        if not CitizenIdValidator.is_valid_pesel(pesel):
            raise ValueError(f"Cannot extract gender: '{pesel}' is not a valid PESEL")

        gender_digit = int(pesel[9])
        return Gender.FEMALE if gender_digit % 2 == 0 else Gender.MALE
