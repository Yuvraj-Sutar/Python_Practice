def prime(No):
     if No > 1:
          for i in range(2, No):
               if (No % i) == 0:
                    return True
          else:
               return False
     else:
          return True
                           
def main():
    value = int(input("Enter the number: "))
    Ans = prime(value)

    if Ans == True:
         print(" The Number is Not Prime ")
    else:
         print("The Number is prime ")


if __name__ == "__main__":
      main()