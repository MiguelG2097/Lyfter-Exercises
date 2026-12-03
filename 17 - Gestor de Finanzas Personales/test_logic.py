
import pytest
from logic import FinanceManager


def test_add_valid_category():
    # Arrange
    manager = FinanceManager()

    # Act
    manager.add_category("Food")

    # Assert
    assert len(manager.categories) == 1
    assert manager.categories[0].name == "Food"


def test_add_empty_category():
    # Arrange
    manager = FinanceManager()

    # Act and Assert
    with pytest.raises(ValueError):
        manager.add_category("   ")

    assert manager.categories == []


def test_add_duplicate_category():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")

    # Act and Assert
    with pytest.raises(ValueError):
        manager.add_category("food")

    assert len(manager.categories) == 1


def test_get_category_names():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")
    manager.add_category("Salary")
    expected_result = ["Food", "Salary"]

    # Act
    result = manager.get_category_names()

    # Assert
    assert result == expected_result


def test_add_valid_expense():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")

    # Act
    manager.add_movement("Supermarket", "35000", "Food", "Expense")

    # Assert
    assert len(manager.movements) == 1
    assert manager.movements[0].title == "Supermarket"
    assert manager.movements[0].amount == 35000.0
    assert manager.movements[0].category == manager.categories[0]
    assert manager.movements[0].movement_type == "Expense"


def test_add_valid_income():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Salary")

    # Act
    manager.add_movement("Monthly salary", "850000", "Salary", "Income")

    # Assert
    assert len(manager.movements) == 1
    assert manager.movements[0].title == "Monthly salary"
    assert manager.movements[0].amount == 850000.0
    assert manager.movements[0].category == manager.categories[0]
    assert manager.movements[0].movement_type == "Income"


def test_add_movement_without_categories():
    # Arrange
    manager = FinanceManager()

    # Act and Assert
    with pytest.raises(ValueError):
        manager.add_movement("Supermarket", 35000, "Food", "Expense")

    assert manager.movements == []


def test_add_movement_with_empty_title():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")

    # Act and Assert
    with pytest.raises(ValueError):
        manager.add_movement("", 35000, "Food", "Expense")

    assert manager.movements == []


def test_validate_non_numeric_amount():
    # Arrange
    manager = FinanceManager()

    # Act and Assert
    with pytest.raises(ValueError):
        manager.validate_amount("hello")


def test_validate_negative_amount():
    # Arrange
    manager = FinanceManager()

    # Act and Assert
    with pytest.raises(ValueError):
        manager.validate_amount(-500)


def test_validate_zero_amount():
    # Arrange
    manager = FinanceManager()

    # Act and Assert
    with pytest.raises(ValueError):
        manager.validate_amount(0)


def test_find_nonexistent_category():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")

    # Act and Assert
    with pytest.raises(ValueError):
        manager.find_category("Transport")


def test_add_invalid_movement_type():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")

    # Act and Assert
    with pytest.raises(ValueError):
        manager.add_movement("Supermarket", 35000, "Food", "Other")

    assert manager.movements == []


def test_get_movements():
    # Arrange
    manager = FinanceManager()
    manager.add_category("Food")
    manager.add_category("Salary")
    manager.add_movement("Supermarket", 35000, "Food", "Expense")
    manager.add_movement("Monthly salary", 850000, "Salary", "Income")

    expected_result = [
        ["Supermarket", 35000.0, "Food", "Expense"],
        ["Monthly salary", 850000.0, "Salary", "Income"]
    ]

    # Act
    result = manager.get_movements()

    # Assert
    assert result == expected_result
