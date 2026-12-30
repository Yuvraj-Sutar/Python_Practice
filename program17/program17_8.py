def patternprint1(No):
    for x in range(1,No+1,1):
        for y in range(1,x+1):
            print(y,end =" ")
        print()

        


def main():
    no = int(input("Enter the number: "))
    patternprint1(no)


if __name__ == "__main__":
    main()