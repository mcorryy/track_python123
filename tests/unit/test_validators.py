import pytest

from src.validators import CitizenIdValidator, Gender

pytestmark = pytest.mark.unit


class TestCitizenIdValidator:
    def test_should_accept_valid_pesel(self) -> None:
        # Arrange
        valid_pesel = "44051401359"

        # Act
        result = CitizenIdValidator.is_valid_pesel(valid_pesel)

        # Assert
        assert result is True, "Valid PESEL should evaluate to True"

    def test_should_reject_pesel_with_corrupted_checksum(self) -> None:
        # Arrange
        corrupted_pesel = "44051401358"

        # Act
        result = CitizenIdValidator.is_valid_pesel(corrupted_pesel)

        # Assert
        assert result is False, "Corrupted checksum must be rejected"

    def test_should_reject_pesel_with_invalid_characters(self) -> None:
        # Arrange & Act & Assert
        assert CitizenIdValidator.is_valid_pesel("4405140135A") is False
        assert CitizenIdValidator.is_valid_pesel("12345") is False

    def test_should_accept_valid_nip(self) -> None:
        # Arrange
        valid_nip = "1234563218"

        # Act
        result = CitizenIdValidator.is_valid_nip(valid_nip)

        # Assert
        assert result is True

    def test_should_extract_female_gender_correctly(self) -> None:
        # Arrange
        female_pesel = "44051401342"  # 10th digit is 4 (even)

        # Act
        gender = CitizenIdValidator.extract_pesel_gender(female_pesel)

        # Assert
        assert gender == Gender.FEMALE
    def test_should_reject_nip_with_invalid_format(self) -> None:
        assert CitizenIdValidator.is_valid_nip("12345") is False
        assert CitizenIdValidator.is_valid_nip("123456321A") is False

    def test_should_reject_nip_when_checksum_remainder_is_ten(self) -> None:
        # 1*4 + 1*6 = 10 -> 10 % 11 == 10 (invalid NIP per Polish rules)
        assert CitizenIdValidator.is_valid_nip("0000010100") is False

    def test_should_raise_error_when_extracting_gender_from_invalid_pesel(self) -> None:
        with pytest.raises(ValueError, match="not a valid PESEL"):
            CitizenIdValidator.extract_pesel_gender("invalid_pesel")
