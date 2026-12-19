
# Unit 2 - Question 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def list_sum(arr, n=None):
    global operations
    operations += 1
    if n is None:
        n = len(arr)
    if n == 0:
        return 0
    return arr[n-1] + list_sum(arr, n-1)

def binary_search(arr, key, low=0, high=None):
    global operations
    operations += 1
    if high is None:
        high = len(arr)-1
    if low > high:
        return -1

    mid = (low + high)//2

    if arr[mid] == key:
        return mid
    elif arr[mid] > key:
        return binary_search(arr, key, low, mid-1)
    else:
        return binary_search(arr, key, mid+1, high)

def greet(name="Student"):
    print("Hello", name)

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Data Pipeline")
    print("6. Default and Keyword Arguments")
    print("7. Operations Count")
    print("0. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(arr))

    elif choice == 4:
        arr = sorted(list(map(int, input("Enter numbers: ").split())))
        key = int(input("Enter search element: "))
        print("Index:", binary_search(arr, key))

    elif choice == 5:
        arr = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, arr))
        even = list(filter(lambda x: x % 2 == 0, clean))
        squared = list(map(lambda x: x*x, even))
        discounted = list(map(lambda x: x*0.9, squared))

        print("Clean:", clean)
        print("Even:", even)
        print("Squared:", squared)
        print("After 10% discount:", discounted)

    elif choice == 6:
        name = input("Enter name: ")
        greet()
        greet(name=name)

    elif choice == 7:
        print("Total recursive operations:", operations)

    elif choice == 0:
        break

    else:
        print("Invalid choice")
