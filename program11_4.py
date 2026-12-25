def reverse(No):
    rev = 0
    while(No > 0):
        dig = No % 10
        rev = rev * 10 + dig
        No = No // 10
    return rev


def main():
    value = int(input("Enter the number: "))
    result = reverse(value)
    print(result)

if __name__ == "__main__":
    main()