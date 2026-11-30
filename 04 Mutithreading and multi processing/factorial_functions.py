
import math
import sys

def computer_factorial(number):
    sys.set_int_max_str_digits(100000)

    print(f"Computing factorial of {number}")

    result = math.factorial(number)

    print(f"Completed: {number}")

    return result
