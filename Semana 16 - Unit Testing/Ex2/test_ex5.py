from Ex5 import upper_lower_letters


def test_upper_lower_letters_with_mixed_letters():
    # Arrange
    input_string = "Hello"
    expected_result = (1, 4)

    # Act
    result = upper_lower_letters(input_string)

    # Assert
    assert result == expected_result


def test_upper_lower_letters_with_uppercase_letters():
    # Arrange
    input_string = "HELLO"
    expected_result = (5, 0)

    # Act
    result = upper_lower_letters(input_string)

    # Assert
    assert result == expected_result


def test_upper_lower_letters_with_lowercase_letters():
    # Arrange
    input_string = "python"
    expected_result = (0, 6)

    # Act
    result = upper_lower_letters(input_string)

    # Assert
    assert result == expected_result