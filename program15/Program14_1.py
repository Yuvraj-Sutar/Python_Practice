Square =lambda No:(No**2)


def ReduceX(Task, Element):
  ret= 0
  
  for No in Element:
    ret = Task(ret , No)
  return ret

def main():
  Data = [1,2,3,4,5,6]
  print("Input Data : ", Data)
  
  rData = ReduceX(Square,Data)
  print("Data after reduce :", rData)

  
if __name__ =="__main__":
  main()