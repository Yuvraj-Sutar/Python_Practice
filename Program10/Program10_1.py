def mul(No):
   i = 1
   
   while i <= 10:
      print(No * i , end = " ")

      i += 1
      
def main():
   A = int(input("Enter a number: "))
   table = mul(A)


if __name__ == "__main__":
  main()