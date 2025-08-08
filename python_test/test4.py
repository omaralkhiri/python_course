# Given a string of digits, you should replace any
# digit below 5 with '0' and any digit 5 and above with '1'. Return the resulting string.
# Note: input will never be an empty string


def digits(number):
    result = []
    for digit in number:
        if digit >= "5":
            result.append("1")
        else:
            result.append("0")
    return ''.join(result)

print(digits("45386"))

