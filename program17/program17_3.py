def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact


def main():
    no = int(input("Enter the number: "))

    result = Factorial(no)

    print("Factorial is:", result)


if __name__ == "__main__":
    main()