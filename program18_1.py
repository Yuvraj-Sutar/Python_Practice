def summation(values):
    sum = 0

    for x in values:
        sum = sum + x

    return sum


def main():
  data = []

  Size = int(input("Enter number element: "))

  print("Please Enter thr Element : ")

  for i in range(Size):
      No = int(input())
      data.append(No)

  Ans = summation(data)

  print("Summation is : ", Ans)


   
if __name__ == "__main__":
      main()