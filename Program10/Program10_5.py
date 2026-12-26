def checkodd(values):
      L = []
      i = 1
      
      while i <= values:
           if i % 2 != 0:
               L.append(i)
           i = i + 1

      print(*L)


def main():

    No = int (input("Enter a Number : "))
    checkodd(No)


if __name__ == "__main__":
      main()