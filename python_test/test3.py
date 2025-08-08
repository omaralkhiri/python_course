# Write a function which calculates the average of the numbers in a given array.
# Note: Empty arrays should return 0.

def calculate_average(numbers):
    if not numbers:  # Check if the array is empty
        return 0
    return sum(numbers) / len(numbers)