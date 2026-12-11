def Factorial(iNo):
    iCnt = 0
    iFact = 0

    iFact = 1
    for iCnt in range(1, iNo + 1):
        iFact = iFact * iCnt

    return iFact

def main():
    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    iRet = Factorial(iValue) 
    print("Factorial is: ",iRet)

if __name__ == "__main__":
    main()