def add():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Addition =", a + b)

def sub():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Subtraction =", a - b)

def mul():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Multiplication =", a * b)

def div():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if b != 0:
        print("Division =", a / b)
    else:
        print("Cannot divide by zero")

def mod():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if b != 0:
        print("Modulus =", a % b)
    else:
        print("Cannot find modulus with zero")


while True:
    print("\n--- Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add()
    elif choice == "2":
        sub()
    elif choice == "3":
        mul()
    elif choice == "4":
        div()
    elif choice == "5":
        mod()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")



#2
    def factors(n):
    print("Factors of", n, "are:")
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")
    print()


def prime_composite(n):
    if n == 1:
        print(n, "is neither prime nor composite")
    else:
        for i in range(2, n):
            if n % i == 0:
                print(n, "is a composite number")
                return
        print(n, "is a prime number")


def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    print("Factorial of", n, "is:", fact)


def multiplication_table(n):
    print("Multiplication table of", n, ":")
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)


n = int(input("Enter a positive integer: "))

if n > 0:
    factors(n)
    prime_composite(n)
    factorial(n)
    multiplication_table(n)
else:
    print("Please enter a positive integer.")