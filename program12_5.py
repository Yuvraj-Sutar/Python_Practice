def PrintNo(No):
    for x in range(No,0,-1):
        print(x,end=" ")

def main():
    No= int(input("Enter the Number :"))
    PrintNo(No)
    
          
if __name__=="__main__":
    main()