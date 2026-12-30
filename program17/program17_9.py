def countdigit(No):
    count = 0
    val = No
    while(val != 0):
        val =val //10
        count = count + 1
    return count

    
def main():
    no = int(input("Enter the number: "))
    result = countdigit(no)
    print("count of digits: ", result)


if __name__ == "__main__":
    main()