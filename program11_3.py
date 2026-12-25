def sum(num):
    total = 0
    while(num > 0):
        total = total + num % 10
        num = num // 10
    return total

def main():
    value = int(input("Enter the number: "))  
    result = sum(value)
    print(result)

if __name__ == "__main__":
    main()