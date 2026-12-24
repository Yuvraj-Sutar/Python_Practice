def summation(values):
    L= []
    i = 1

    while i <= values:
        L.append(i)
        i = i + 1
    return sum(L)

def main():
    A = int(input("Enter a number: "))
    print(summation(A))


if __name__ == "__main__":
      main()
 

# Output:
# Enter a number: 5
# 15
