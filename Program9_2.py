def ChkGreater(A ,B):
  if A > B:
    print(A, "is greater ")
  else:
    print(B, "is greater")

def main():
  A = int(input("Enter first number: "))
  B = int(input("Enter second number: "))
  ChkGreater(A ,B)

if __name__ == "__main__":
  main()

# PS C:\Users\LENOVO\Desktop\Assignment\Assignment 9> py Ass9Que2.py
# Enter first number: 10
# Enter second number: 20
# 20 is greater than
