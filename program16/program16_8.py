def patternprint(N0):
  for x in range(N0):
        print("*",end=" ")

def main ():
  no = int(input("Enter the number: "))
  patternprint(no)
  

if __name__ == "__main__":
  main()