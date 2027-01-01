def Minimum(values):
    min = values[0]

    for x in values:
        if x < min:
            min = x 


    return min


def main():
  data = []

  Size = int(input("Enter number element: "))

  print("Please Enter thr Element : ")

  for i in range(Size):
      No = int(input())
      data.append(No)

  Ans = Minimum(data)

  print("Minimum is : ", Ans)

   
if __name__ == "__main__":
      main()