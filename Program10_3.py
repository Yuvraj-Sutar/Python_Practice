def factorial(values):
    L= []
    i = 1 

    while i <= values:
        L.append(i)
        i = i + 1

    fact = 1
    for i in L:
        fact = fact * i
    return fact    

def main():
    A = int(input("Enter a number: "))
    print(factorial(A))
       
if __name__ == "__main__":
      main()
