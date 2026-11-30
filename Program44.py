class Iteration:

    def display(iNo):

        iCnt = 0

        if(iNo <= 0):
           iNo = -iNo

        for iCnt in range(iNo):
            print("Jay Ganesh...")

def main():
    iValue = 0

    print("Enter the frequnecy: ")
    iValue = int(input())

    Iteration.display(iValue)

if __name__ == "__main__":
    main()