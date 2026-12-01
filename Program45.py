class Iteration:

    def display(self, iNo):

        iCnt = 0

        if(iNo <= 0):
           iNo = -iNo

        for iCnt in range(iNo):
            print("-------------")
            print("Jay Ganesh...")
            print("-------------")

def main():
    iValue = 0

    print("Enter the frequnecy: ")
    iValue = int(input())

    iteration = Iteration()

    iteration.display(iValue)

if __name__ == "__main__":
    main()