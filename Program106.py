class Digit:

    def avgDigits(iNo):

        iDigit = 0
        iSum = 0
        iCount = 0
        fAvg = 0.0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            iCount += 1
            iSum = iSum + iDigit

            iNo = iNo // 10

        fAvg = iSum / iCount

        return fAvg

def main():

    iValue = 0
    fRet = 0.0

    print("Enter the number: ")
    iValue = int(input())

    fRet = Digit.avgDigits(iValue)
    print("Average of digits in the number: ", fRet)

if __name__ == "__main__":
    main()