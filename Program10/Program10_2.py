def summation(values):
    sum = 0
    

    while (values > 0):
        sum = sum + values
        values = values - 1
    return sum

def main():
    A = int(input("Enter a number: "))
    ans=(summation(A))
    print(ans)


if __name__ == "__main__":
      main()
 

# Output:
# Enter a number: 5
# 15
