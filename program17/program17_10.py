def AdditionDigit(No):
    Sum = 0
    val = No

    while(val != 0):
        digit = val % 10
        Sum = Sum + digit
        val = val // 10

    return Sum


def main():
    no = int(input("Enter the number: "))
    result = AdditionDigit(no)
    print("Addition of digits:", result)


if __name__ == "__main__":
    main()