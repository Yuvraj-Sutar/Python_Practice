Max = lambda A, B, C: A if A > B and A > C else (B if B > C else C)

def main():
  Values1 =(int(input("Enter the first  Number:")))
  Values2 =(int(input("Enter the second Number:")))
  Values3 =(int(input("Enter the third Number:")))
  result =Max(Values1,Values2,Values3)

  print("The minimum of number :",result)

if __name__ == "__main__":
  main()