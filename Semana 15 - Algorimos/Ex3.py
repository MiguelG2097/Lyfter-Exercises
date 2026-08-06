### Bubble Sort ###

def bubble_sort(numbers):  # O(1)
    total_numbers = len(numbers)  # O(1)

    for round_number in range(total_numbers - 1):  # O(n)
        swapped = False  # O(1)

        for position in range(total_numbers - 1 - round_number):  # O(n^2)
            left_number = numbers[position]  # O(1)
            right_number = numbers[position + 1]  # O(1)

            if left_number > right_number:  # O(1)
                numbers[position] = right_number  # O(1)
                numbers[position + 1] = left_number  # O(1)
                swapped = True  # O(1)

        if swapped == False:  # O(1)
            break  # O(1)


my_list = [18, -11, 68, 6, 32, 53, -2]  # O(1)

bubble_sort(my_list)  # O(n^2)

print(my_list)  # O(1)

### print_numbers_times_2 ###

def print_numbers_times_2(numbers_list):  # O(1)
	for number in numbers_list:  # O(n)
		print(number * 2)  # O(1)
                
### check_if_lists_have_an_equal ###

def check_if_lists_have_an_equal(list_a, list_b):  # O(1)
	for element_a in list_a:  # O(n)
		for element_b in list_b:  # O(n)
			if element_a == element_b:  # O(1)
				return True  # O(1)
				
	return False  # O(1)

### print_10_or_less_elements ###

def print_10_or_less_elements(list_to_print):  # O(1)
	list_len = len(list_to_print)  # O(1)

	for index in range(min(list_len, 10)):  # O(1)
		print(list_to_print[index])  # O(1)

# The number 10 is a fixed constant and does not grow with the input size.
# Therefore, the algorithm is considered constant time: O(1).

### generate_list_trios ### 

def generate_list_trios(list_a, list_b, list_c):  # O(1)
	result_list = []  # O(1)

	for element_a in list_a:  # O(n)
		for element_b in list_b:  # O(n)
			for element_c in list_c:  # O(n)
				result_list.append(f'{element_a} {element_b} {element_c}')  # O(1)
				
	return result_list  # O(1)