def bubble_sort_right_to_left(numbers):
    total_numbers = len(numbers)

    for round_number in range(total_numbers - 1):
        swapped = False

        for position in range(total_numbers - 1, round_number, -1):
            right_number = numbers[position]
            left_number = numbers[position - 1]

            if right_number < left_number:
                numbers[position] = left_number
                numbers[position - 1] = right_number
                swapped = True

        if swapped == False:
            break


my_list = [18, -11, 68, 6, 32, 53, -2]

bubble_sort_right_to_left(my_list)

print(my_list)