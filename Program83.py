
def CheckPrime(iNo):
    iCnt = 0

    if(iNo <= 1):
        return False

    for iCnt in range(2, (iNo // 2) + 1):
        if((iNo % iCnt) == 0):
            break

    else:
        return True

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
