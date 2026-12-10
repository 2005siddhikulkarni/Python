class Iteration:

    def Summation(self, iNo):

        iCnt = 0
        iSum = 0

        for iCnt in range(1,iNo + 1):

            iSum = iSum + iCnt

        return iSum

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    iteration = Iteration()

    iRet = iteration.Summation(iValue)
    print("Addition is: ", iRet)

if __name__ == "__main__":
    main()