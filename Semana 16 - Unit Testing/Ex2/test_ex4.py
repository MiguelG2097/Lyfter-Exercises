from Ex4 import convert_string


def test_convert_string_with_word():
    # Arrange
    input_string = "hello"
    expected_result = "olleh"

    # Act
    result = convert_string(input_string)

    # Assert
    assert result == expected_result


def test_convert_string_with_sentence():
    # Arrange
    input_string = "hello world"
    expected_result = "dlrow olleh"

    # Act
    result = convert_string(input_string)

    # Assert
    assert result == expected_result


def test_convert_string_with_numbers():
    # Arrange
    input_string = "12345"
    expected_result = "54321"

    # Act
    result = convert_string(input_string)

    # Assert
    assert result == expected_result