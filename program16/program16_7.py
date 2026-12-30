def ChkNum(num):
  if (num%5 == 0):
    return True
  else:
    return False
def main ():
  value = int(input("Enter the number: "))
  result = ChkNum(value)
  print(result)
if __name__ == "__main__":
  main()