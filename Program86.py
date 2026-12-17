def CheckPrime(iNo):

    iCnt = 0
    bFlag = False

    bFlag = True
    for iCnt in range(2, (iNo // 2) + 1):

        if((iNo % iCnt)== 0):

            bFlag = False

    return bFlag

def main():
    
    iValue = 0
    bRet = False

    print("Enter the number: ")
    iValue = int(input())

    bRet = CheckPrime(iValue)

    if(bRet):
        print(iValue, " is a prime number")

    else:
        print(iValue, " is not a prime number")

if __name__ == "__main__":
    main()