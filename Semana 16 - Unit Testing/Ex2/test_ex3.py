from Ex3 import sum_list


def test_sum_list_with_positive_numbers():
    # Arrange
    input_list = [10, 20, 30, 40]
    expected_result = 100

    # Act
    result = sum_list(input_list)

    # Assert
    assert result == expected_result


def test_sum_list_with_negative_numbers():
    # Arrange
    input_list = [-10, -20, -30]
    expected_result = -60

    # Act
    result = sum_list(input_list)

    # Assert
    assert result == expected_result


def test_sum_list_with_mixed_numbers():
    # Arrange
    input_list = [-10, 20, -5, 15]
    expected_result = 20

    # Act
    result = sum_list(input_list)

    # Assert
    assert result == expected_result