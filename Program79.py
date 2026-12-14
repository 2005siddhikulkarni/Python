def CheckPrime(iNo):
    iCnt = 0
    iSum = 0

    for iCnt in range(1, (iNo // 2) + 1):
        if((iNo % iCnt)== 0):
            iSum = iSum + iCnt

    if(iSum == 1):
        return True 

    else:
        return False

def main():

    iValue = 0
    bRet = False

    print("Enter the number: ")
    iValue = int(input())

    bRet = CheckPrime(iValue)

    if(bRet == True):
        print("It is a prime number")

    else:
        print("It is not a prime number")

if __name__ == "__main__":
    main()