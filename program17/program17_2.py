def patternprint(No):
    for x in range(No):
        for y in range(No):
            print("*", end=" ")
        print()


def main():
    no = int(input("Enter the number: "))
    patternprint(no)


if __name__ == "__main__":
    main()