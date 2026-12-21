class Digit:

    def sumDigit(self, iNo):

        iSum = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iSum = iSum + (iNo % 10)
            iNo = iNo // 10

        return iSum

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    digit = Digit()
    iRet = digit.sumDigit(iValue)
    print("Summation of digits in number: ", iRet)

if __name__ == "__main__":
    main()