def Cube(A):
  
  result= A * A * A
  return result

def main():
  A = int(input("Enter number: "))
  result = Cube(A)
  print("Cube of ", result)

if __name__ == "__main__":
  main()

# PS C:\Users\LENOVO\Desktop\Assignment\Assignment 9> py Ass9Que4.py
# Enter number: 5
# Cube of  5 is  125

