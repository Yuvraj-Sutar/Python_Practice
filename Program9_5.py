def Check(A):
  if A % 3 == 0 and A % 5 == 0:
    print(A, "is divisible by both 3 and 5")
  else:
    print(A, "is not divisible by both 3 and 5")

def main():
  A = int(input("Enter number: "))
  Check(A)

if __name__ == "__main__":
  main()

# PS C:\Users\LENOVO\Desktop\Assignment\Assignment 9> py Ass9Que5.py
# Enter number: 15
# 15 is divisible by both 3 and 5
# PS C:\Users\LENOVO\Desktop\Assignment\Assignment 9> py Ass9Que5.py
# Enter number: 14
# 14 is not divisible by both 3 and 5 