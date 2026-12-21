def CountDigit(iNo):

    iCount = 0

    if(iNo < 0):

        iNo = -iNo

    while(iNo != 0):

        iNo = iNo // 10
        iCount += 1

    return iCount

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    iRet = CountDigit(iValue)
    print("Count of digits in number: ",iRet)

if __name__ == "__main__":
    main()