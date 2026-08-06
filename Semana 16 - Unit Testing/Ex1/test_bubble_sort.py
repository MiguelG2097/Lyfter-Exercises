import pytest

from bubble_sort import bubble_sort


def test_bubble_sort_with_small_list():
    # Arrange
    input_list = [18, -11, 68, 6, 32, 53, -2]
    expected_result = [-11, -2, 6, 18, 32, 53, 68]

    # Act
    bubble_sort(input_list)

    # Assert
    assert input_list == expected_result


def test_bubble_sort_with_large_list():
    # Arrange
    input_list = list(range(150, 0, -1))
    expected_result = list(range(1, 151))

    # Act
    bubble_sort(input_list)

    # Assert
    assert input_list == expected_result


def test_bubble_sort_with_empty_list():
    # Arrange
    input_list = []
    expected_result = []

    # Act
    bubble_sort(input_list)

    # Assert
    assert input_list == expected_result


def test_bubble_sort_throws_exception_when_parameter_is_not_a_list():
    # Arrange
    input_value = 123

    # Act / Assert
    with pytest.raises(TypeError):
        bubble_sort(input_value)