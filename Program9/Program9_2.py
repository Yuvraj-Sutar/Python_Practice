def ChkGreater(A ,B):
  if A > B:
    return True
  else:
    return False

def main():
  A = int(input("Enter first number: "))
  B = int(input("Enter second number: "))
  ChkGreater(A ,B)
  if ChkGreater(A ,B) == True:
    print(A, "is greater than", B)
  else:
    print(B, "is greater than", A)

if __name__ == "__main__":
  main()

# PS C:\Users\LENOVO\Desktop\Assignment\Assignment 9> py Ass9Que2.py
# Enter first number: 10
# Enter second number: 20
# 20 is greater than
