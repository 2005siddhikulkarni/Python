class Digit:

    def sumDigits(self, iNo):

        iDigit = 0
        iSum = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            iSum = iSum + iDigit

            iNo = iNo // 10

        return iSum

def main():

    iValue = 0
    iRet = 0

    print("Enter the number: ")
    iValue = int(input())

    digit = Digit()
    iRet = digit.sumDigits(iValue)
    print("Summation of digits in number is: ", iRet)
    
if __name__ == "__main__":
    main()