def Maximum(values):
    max = 0

    for x in values:
        if x > max:
            max = x 

    return max


def main():
  data = []

  Size = int(input("Enter number element: "))

  print("Please Enter thr Element : ")

  for i in range(Size):
      No = int(input())
      data.append(No)

  Ans = Maximum(data)

  print("Maximum is : ", Ans)

   
if __name__ == "__main__":
      main()