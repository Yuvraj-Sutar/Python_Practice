def Area_Of_Rectangle(L, B):
    Area = L * B
    print("Area of Rectangle:", Area)


def main():
    Length = float(input("Enter Length: "))
    Breadth = float(input("Enter Breadth: "))

    Area_Of_Rectangle(Length, Breadth)


if __name__ == "__main__":
    main()