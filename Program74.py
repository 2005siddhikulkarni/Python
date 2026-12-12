def SumFactors(iNo):

    iCnt = 0
    iSum = 0

    for iCnt in range(1,(iNo // 2) + 1):

        if((iNo % iCnt)== 0):

            iSum = iSum + iCnt

    return iSum

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    iRet = SumFactors(iValue)
    print("Summation of factors is: ",iRet)

if __name__ == "__main__":
    main()