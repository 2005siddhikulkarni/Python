def Multiplication(iNo):

    iCnt = 0
    iMul = 0

    iMul = 1
    for iCnt in range(1,iNo + 1):

        iMul = iMul * iCnt

    return iMul

def main():
    iValue = 0
    iRet = 0

    print("Enter the frequency: ")
    iValue = int(input())

    iRet = Multiplication(iValue)
    print("Multiplication is: ",iRet)

if __name__ == "__main__":
    main()