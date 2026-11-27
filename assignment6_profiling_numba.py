# Assignment 6: Compare the run time of normal Python and Numba

import time
from functools import wraps

from numba import njit


# Step 1: decorator to find the run time of a function
def profile(func):
    @wraps(func)
    def wrapper(n):
        start = time.perf_counter()
        result = func(n)
        wrapper.time_taken = time.perf_counter() - start
        print(f"{func.__name__} took {wrapper.time_taken:.6f} seconds")
        return result
    return wrapper


# Step 2: normal Python function
@profile
def normal_simulation(n):
    total = 0.0  # decimal value, so Numba has to actually run the loop below
    for i in range(n):
        total += 4.0 + 3.0
    return total


# Step 3: same function using Numba (@profile must be above @njit)
@profile
@njit
def numba_simulation(n):
    total = 0.0
    for i in range(n):
        total += 4.0 + 3.0
    return total


# Step 4: check how much time each function takes
def main():
    try:
        n = int(input("Enter number of simulations: "))
    except ValueError:
        print("Please enter a whole number")
        return

    if n <= 0:
        print("Number must be greater than 0")
        return

    print("\nNormal Python")
    print("Result:", normal_simulation(n))

    # the first Numba call also includes the time taken to compile
    print("\nNumba - first call")
    print("Result:", numba_simulation(n))
    first_time = numba_simulation.time_taken

    print("\nNumba - second call")
    print("Result:", numba_simulation(n))
    second_time = numba_simulation.time_taken

    print("\n--- Summary ---")
    print(f"Normal Python     : {normal_simulation.time_taken:.6f} sec")
    print(f"Numba first call  : {first_time:.6f} sec")
    print(f"Numba second call : {second_time:.6f} sec")


if __name__ == "__main__":
    main()
