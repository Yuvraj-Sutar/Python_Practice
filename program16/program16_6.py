def Check(num):
  if (num == 0):
    print(" zero ")
  elif(num > 0):
    print("positive number")
  else:
    print("Negative Number")
def main ():
  value = int(input("Enter the number: "))
  Check(value)

if __name__ == "__main__":
  main()