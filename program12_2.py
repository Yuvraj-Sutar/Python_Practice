def Factors(No):
    for x in range(1, No + 1):
        if No % x == 0:
            print(x,end=" ")


def main():
    Value = int(input("Enter a number: "))
    Factors(Value)
    


if __name__ == "__main__":
    main()