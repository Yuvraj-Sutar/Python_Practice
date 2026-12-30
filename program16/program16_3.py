def Add(num1,num2):
  sum = num1 + num2
  return sum
def main ():
  value1 = int(input("Enter the number: "))
  value2 = int(input("Enter the number: "))
  ans = Add(value1,value2)
  print(ans)

if __name__ == "__main__":
  main()