# Challenge 61 - Exercise 5: Sum of First N Natural Numbers

n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Please enter a non-negative integer.")
else:
    total = 0
    i = 1

    while i <= n:
        total += i
        i += 1

    print("Sum =", total)
