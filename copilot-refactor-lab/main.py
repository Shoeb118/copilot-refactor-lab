def bubble_sort(values):
    """Return a sorted copy of a list using bubble sort.

    Args:
        values: The list of values to sort. Values must support comparison
            and preserve their original order when equal.

    Returns:
        A new list containing the values in ascending order.

    """
    # This function has been refactored.
    sorted_values = values.copy()

    for i in range(len(sorted_values)):
        swapped = False

        for j in range(len(sorted_values) - i - 1):
            if sorted_values[j] > sorted_values[j + 1]:
                sorted_values[j], sorted_values[j + 1] = (
                    sorted_values[j + 1],
                    sorted_values[j],
                )
                swapped = True

        if not swapped:
            break

    return sorted_values


def sum_of_squares(numbers):
    """Return the sum of squares of all numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.

    """
    # This function has been simplified.
    return sum(number**2 for number in numbers)