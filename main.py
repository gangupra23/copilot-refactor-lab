def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in an iterable."""
    # This sum_of_squares function has been simplified.
    return sum(n * n for n in numbers)

def bubble_sort(values):
    """Sort a copy of an iterable in ascending order using bubble sort."""
    # This bubble_sort function has been refactored.
    values = values.copy()

    for end in range(len(values) - 1, 0, -1):
        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]

    return values
