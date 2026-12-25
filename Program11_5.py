def pelindrome(No):
      rev =0
      temp = No
      while(No > 0):
          dig = No % 10
          rev = (rev * 10) + dig
          No = No // 10
      if (rev == temp):
          return True
      else:
          return False
      
def main():
      value = int(input("Enter the number: "))
      Ans = pelindrome(value)
      if Ans == True:
          print(" The Number is Pelindrome ")
      else:
          print("The Number is Not Pelindrome ")

if __name__ == "__main__":
      main()