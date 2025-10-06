"""
Unit Tests for Calculator
Tests multiplication and division with different cases
"""
import pytest
from src.calculator import multiply, divide

class TestMultiplyDivide:
    """Test multiplication and division operations"""
    
    # ---------------- Multiplication Tests ----------------
    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers"""
        assert multiply(3, 4) == 12
        assert multiply(7, 8) == 56

    def test_multiply_by_zero(self):
        """Test multiplying by zero"""
        assert multiply(5, 0) == 0
        assert multiply(0, 10) == 0

    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers"""
        assert multiply(-2, 3) == -6
        assert multiply(-4, -5) == 20

    def test_multiply_input_validation(self):
        """Test multiply rejects non-numeric inputs"""
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            multiply("5", 3)
        with pytest.raises(TypeError, match="Both arguments must be numbers"):
            multiply(5, "3")
    
    # ---------------- Division Tests ----------------
    def test_divide_positive_numbers(self):
        """Test dividing positive numbers"""
        assert divide(10, 2) == 5
        assert divide(15, 3) == 5

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers"""
        assert divide(-10, 2) == -5
        assert divide(-12, -3) == 4

    def test_divide_by_zero(self):
        """Test division by zero raises error"""
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_divide_input_validation(self):
        """Test divide rejects non-numeric inputs"""
        with pytest.raises(TypeError, match="Division requires numeric inputs"):
            divide("10", 2)
        with pytest.raises(TypeError, match="Division requires numeric inputs"):
            divide(10, "2")
