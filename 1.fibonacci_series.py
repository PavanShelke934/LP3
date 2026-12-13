import time

def fibonacci_recursive(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_non_recursive(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

n = int(input("Enter the number of elements:"))

print("\nFibonacci Sequence (Recursive): ",end="")
start = time.perf_counter()

for i in range(n):
    print(fibonacci_recursive(i),end=" ")

end = time.perf_counter()
recursive_time = (end - start) * 1_000_000

print("\nFibonacci Sequence (Non-Recursive): ",end="")
start = time.perf_counter()

fibonacci_non_recursive(n)

end = time.perf_counter()
non_recursive_time = (end - start) * 1_000_000


print("\n\nTime and Space Complexity Analysis")

print(f"Recursive Time Taken: {recursive_time:.2f} microseconds")
print("Recursive Time Complexity: O(2^n)")
print("Recursive Space Complexity: O(n)")

print(f"\nNon-Recursive Time Taken: {non_recursive_time:.2f} microseconds")
print("Non-Recursive Time Complexity: O(n)")
print("Non-Recursive Space Complexity: O(1)")
