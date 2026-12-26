def factorial(values):
   fact = 1
   while (values > 0):
       fact = fact * values
       values = values - 1
   return fact   

def main():
    A = int(input("Enter a number: "))
    ans = factorial(A)
    print(ans)
        
if __name__ == "__main__":
      main()