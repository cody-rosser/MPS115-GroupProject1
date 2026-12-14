import numpy as np

def sieve(n):
    """The Sieve of Eratosthenes returns the number of primes less than or equal to n."""
    numbers = list(range(2,n+1))
    for i in range(2,int(np.sqrt(n))+1):
        for j in range(i,n+1):
            if j % i == 0 and j in numbers and i != j:
                numbers.remove(j)    
    return numbers

def sums_of_squares(n):
    """Counts the number of ways the integer n can be written as a sum of two squares."""
    count = 0
    x_values = np.linspace(0,n,n+1)
    y_values = np.linspace(0,n,n+1)
    for x in x_values:
        for y in y_values:
            if x**2 + y**2 == n:
                count += 1
    return count

N = 10
print(f"{"n":5}{"n (mod 4)":10}{"# of sums":8}")
for i in range(N+1):
    print(f"{i:<5}{i%4:<10}{sums_of_squares(i):<8}")