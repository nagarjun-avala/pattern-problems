def pattern1(n):
    for i in range(n):
        for j in range(i + 1):
            print("*", end=" ")
        print()

def pattern2(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end=" ")
        for k in range(i + 1):
            print("*", end=" ")
        print()

def pattern3(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end=" ")
        for k in range(2 * i + 1):
            print("*", end=" ")
        print()

if __name__ == "__main__":
    print("Choose a pattern to print:")
    print("1. Left aligned triangle")
    print("2. Right aligned triangle")
    print("3. Pyramid")
    choice = int(input("Enter your choice (1-3): "))
    n = int(input("Enter the number of rows: "))

    if choice == 1:
        pattern1(n)
    elif choice == 2:
        pattern2(n)
    elif choice == 3:
        pattern3(n)
    else:
        print("Invalid choice.")