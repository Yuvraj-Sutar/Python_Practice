def Count(No):
  count = 0
  while(No > 0):
      No = No  //10
      count = count + 1
  return count

def main():
   value = int(input("Enter the number: "))
   Ans = Count(value)
   print(Ans) 



if __name__ == "__main__":
    main()