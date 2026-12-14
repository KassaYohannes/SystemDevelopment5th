"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


@pytest.fixture
def calc():
    """Shared system under test (SUT)."""
    return Calculator()


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self, calc):
        # Arrange
        a, b, expected = 5, 3, 8
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_negative_numbers(self, calc):
        # Arrange
        a, b, expected = -5, -3, -8
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_positive_and_negative(self, calc):
        # Arrange
        a, b, expected = 5, -3, 2
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_negative_and_positive(self, calc):
        # Arrange
        a, b, expected = -5, 3, -2
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_positive_with_zero(self, calc):
        # Arrange
        a, b, expected = 5, 0, 5
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_zero_with_positive(self, calc):
        # Arrange
        a, b, expected = 0, 5, 5
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == expected

    def test_add_floats(self, calc):
        # Arrange
        a, b, expected = 2.5, 3.7, 6.2
        # Act
        result = calc.add(a, b)
        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self, calc):
        # Arrange
        a, b, expected = 10, 3, 7
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == expected

    def test_subtract_negative_numbers(self, calc):
        # Arrange
        a, b, expected = -10, -3, -7
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == expected

    def test_subtract_positive_and_negative(self, calc):
        # Arrange
        a, b, expected = 5, -3, 8
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == expected

    def test_subtract_resulting_in_negative(self, calc):
        # Arrange
        a, b, expected = 3, 10, -7
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == expected

    def test_subtract_zero(self, calc):
        # Arrange
        a, b, expected = 5, 0, 5
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == expected

    def test_subtract_floats(self, calc):
        # Arrange
        a, b, expected = 5.5, 2.2, 3.3
        # Act
        result = calc.subtract(a, b)
        # Assert
        assert result == pytest.approx(expected)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self, calc):
        # Arrange
        a, b, expected = 4, 5, 20
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == expected

    def test_multiply_negative_numbers(self, calc):
        # Arrange
        a, b, expected = -4, -5, 20
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == expected

    def test_multiply_positive_and_negative(self, calc):
        # Arrange
        a, b, expected = 4, -5, -20
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == expected

    def test_multiply_by_zero(self, calc):
        # Arrange
        a, b, expected = 123, 0, 0
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == expected

    def test_multiply_by_one(self, calc):
        # Arrange
        a, b, expected = 7, 1, 7
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == expected

    def test_multiply_floats(self, calc):
        # Arrange
        a, b, expected = 2.5, 4.0, 10.0
        # Act
        result = calc.multiply(a, b)
        # Assert
        assert result == pytest.approx(expected)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self, calc):
        # Arrange
        a, b, expected = 10, 2, 5.0
        # Act
        result = calc.divide(a, b)
        # Assert
        assert result == expected

    def test_divide_negative_numbers(self, calc):
        # Arrange
        a, b, expected = -10, -2, 5.0
        # Act
        result = calc.divide(a, b)
        # Assert
        assert result == expected

    def test_divide_positive_by_negative(self, calc):
        # Arrange
        a, b, expected = 10, -2, -5.0
        # Act
        result = calc.divide(a, b)
        # Assert
        assert result == expected

    def test_divide_non_integer_result(self, calc):
        # Arrange
        a, b, expected = 7, 2, 3.5
        # Act
        result = calc.divide(a, b)
        # Assert
        assert result == expected

    def test_divide_zero_numerator(self, calc):
        # Arrange
        a, b, expected = 0, 5, 0.0
        # Act
        result = calc.divide(a, b)
        # Assert
        assert result == expected

    def test_divide_by_zero_raises_value_error(self, calc):
        # Arrange
        a, b = 10, 0
        # Act & Assert
        with pytest.raises(ValueError, match=r"^Cannot divide by zero$"):
            calc.divide(a, b)

    def test_divide_out_of_range_checked_before_zero(self, calc):
        # Arrange
        a, b = 1000001, 0
        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)


OPERATIONS = ["add", "subtract", "multiply", "divide"]


class TestInputRange:
    """Exercise 2: inputs outside [-1,000,000, 1,000,000] must raise InvalidInputException."""

    @pytest.mark.parametrize("op", OPERATIONS)
    def test_first_arg_above_max_raises(self, calc, op):
        # Arrange
        a, b = 1000001, 1
        # Act & Assert
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, op)(a, b)

    @pytest.mark.parametrize("op", OPERATIONS)
    def test_first_arg_below_min_raises(self, calc, op):
        # Arrange
        a, b = -1000001, 1
        # Act & Assert
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, op)(a, b)

    @pytest.mark.parametrize("op", OPERATIONS)
    def test_second_arg_above_max_raises(self, calc, op):
        # Arrange
        a, b = 1, 1000001
        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, op)(a, b)

    @pytest.mark.parametrize("op", OPERATIONS)
    def test_second_arg_below_min_raises(self, calc, op):
        # Arrange
        a, b = 1, -1000001
        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, op)(a, b)

    @pytest.mark.parametrize("op, expected", [
        ("add", 1000001),
        ("subtract", 999999),
        ("multiply", 1000000),
        ("divide", 1000000.0),
    ])
    def test_max_boundary_is_accepted(self, calc, op, expected):
        # Arrange
        a, b = 1000000, 1
        # Act
        result = getattr(calc, op)(a, b)
        # Assert
        assert result == expected

    @pytest.mark.parametrize("op, expected", [
        ("add", -999999),
        ("subtract", -1000001),
        ("multiply", -1000000),
        ("divide", -1000000.0),
    ])
    def test_min_boundary_is_accepted(self, calc, op, expected):
        # Arrange
        a, b = -1000000, 1
        # Act
        result = getattr(calc, op)(a, b)
        # Assert
        assert result == expected
