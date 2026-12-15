def CheckPrime(iNo):
    iCnt = 0
    iSum = 0

    for iCnt in range(2, (iNo // 2) + 1):
        if((iNo % iCnt)== 0):
            iSum = iSum + iCnt

    if(iSum == 0):
        return True 

    else:
        return False

def main():

    iValue = 0
    bRet = False

    print("Enter the number: ")
    iValue = int(input())

    bRet = CheckPrime(iValue)

    if(bRet):
        print("It is a prime number")

    else:
        print("It is not a prime number")

if __name__ == "__main__":
    main()