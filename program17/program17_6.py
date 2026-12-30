def patternprint1(No):
    for x in range(No, 0, -1):
        for y in range(x):
            print("*", end=" ")
        print()


def main():
    no = int(input("Enter the number: "))
    patternprint1(no)


if __name__ == "__main__":
    main()