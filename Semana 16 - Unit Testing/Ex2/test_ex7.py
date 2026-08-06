from Ex7 import is_prime


def test_is_prime_with_prime_number():
    # Arrange
    input_number = 7
    expected_result = True

    # Act
    result = is_prime(input_number)

    # Assert
    assert result == expected_result


def test_is_prime_with_non_prime_number():
    # Arrange
    input_number = 10
    expected_result = False

    # Act
    result = is_prime(input_number)

    # Assert
    assert result == expected_result


def test_is_prime_with_number_lower_than_two():
    # Arrange
    input_number = 1
    expected_result = False

    # Act
    result = is_prime(input_number)

    # Assert
    assert result == expected_result