def bubble_sort(numbers):
    total_numbers = len(numbers)

    for round_number in range(total_numbers - 1):
        swapped = False

        for position in range(total_numbers - 1 - round_number):
            left_number = numbers[position]
            right_number = numbers[position + 1]

            if left_number > right_number:
                numbers[position] = right_number
                numbers[position + 1] = left_number
                swapped = True

        if swapped == False:
            break


my_list = [18, -11, 68, 6, 32, 53, -2]

bubble_sort(my_list)

print(my_list)