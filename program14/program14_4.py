Minimum = lambda A,B:A if A < B else B 

def main():
  Values1 =(int(input("Enter the Number:")))
  Values2 =(int(input("Enter the Number:")))
  result =Minimum(Values1,Values2)

  print("The minimum of number :",result)

if __name__ == "__main__":
  main()