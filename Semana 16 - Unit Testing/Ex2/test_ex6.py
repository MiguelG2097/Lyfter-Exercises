from Ex6 import alphabetic_string


def test_alphabetic_string_with_three_words():
    # Arrange
    input_string = "banana-apple-cherry"
    expected_result = "apple-banana-cherry"

    # Act
    result = alphabetic_string(input_string)

    # Assert
    assert result == expected_result


def test_alphabetic_string_with_four_words():
    # Arrange
    input_string = "zebra-dog-cat-apple"
    expected_result = "apple-cat-dog-zebra"

    # Act
    result = alphabetic_string(input_string)

    # Assert
    assert result == expected_result


def test_alphabetic_string_already_sorted():
    # Arrange
    input_string = "apple-banana-orange"
    expected_result = "apple-banana-orange"

    # Act
    result = alphabetic_string(input_string)

    # Assert
    assert result == expected_result