def mul(No):
   i = 1

   for i in range(1, 11):
       print(No * i, end = " ")

def main():
   A = int(input("Enter a number: "))
   mul(A)

if __name__ == "__main__":
  main()

# Output:-
# # Enter a number: 4
# 4 8 12 16 20 24 28 32 36 40 git rebase --continue