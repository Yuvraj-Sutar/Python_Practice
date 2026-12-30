import Arithmetic

def main ():

  A = int(input("Enter the First Number: "))
  B = int(input("Enter the Second Number: "))


  print("Addition:", Arithmetic.Addition(A, B))

  print("Subtraction:", Arithmetic.Subtraction(A, B))

  print("Multiplication:", Arithmetic.Multiplication(A, B))

  print("Division:", Arithmetic.Division(A, B))


if __name__ == "__main__":
  main()