class Digit:

    def countDigits(iNo):

        iCount = 0

        if(iNo < 0):
            
            iNo = -iNo

        while(iNo != 0):

            iCount = iCount + 1

            iNo = iNo // 10

        return iCount

    def sumDigits(iNo):

        iDigit = 0
        iSum = 0

        if(iNo < 0):
        
            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            iSum = iSum + iDigit

            iNo = iNo // 10

        return iSum

    def avgDigits(iTotal, iFrequency):

        fAvg = 0.0

        fAvg = iTotal / iFrequency

        return fAvg

def main():

    iValue = 0
    fRet = 0.0
    iSum = 0
    iCount = 0

    print("Enter the number: ")
    iValue = int(input())

    iSum = Digit.sumDigits(iValue)
    iCount = Digit.countDigits(iValue)

    fRet = Digit.avgDigits(iSum , iCount)

    print("Number of digits in the number is: ", iCount)
    print("Summation of digits in the number is: ", iSum)
    print("Average of digits in the number is: ", fRet)

if __name__ == "__main__":
    main()