def checkfrequency(values, target):
    count = 0
    for x in values:
        if x == target:
            count = count + 1
    return count


def main():
  data = []

  Size = int(input("Enter number element: "))

  print("Please Enter thr Element : ")

  for i in range(Size):
      No = int(input())
      data.append(No)

  target = int(input("Enter the element to check frequency: "))
  Ans = checkfrequency(data, target)

  print("Frequency is : ", Ans)

   
if __name__ == "__main__":
      main()