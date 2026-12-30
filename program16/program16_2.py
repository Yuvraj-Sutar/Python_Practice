def ChkNum(num):
  if (num%2 == 0):
    print("Number is Even")
  else:
    print("Number is odd")
def main ():
  value = int(input("Enter the number: "))
  ChkNum(value)

if __name__ == "__main__":
  main()