def countDigits(iNo):

    iDigit = 0
    iCount = 0

    if(iNo < 0):

        iNo = -iNo

    while(iNo != 0):

        iDigit = iNo % 10

        iCount = iCount + 1

        iNo = iNo // 10

    return iCount

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    iRet = countDigits(iValue)
    print("Number of digits in the number: ", iRet)

if __name__ == "__main__":
    main()