class Digit:

    def Reverse(self, iNo):

        iDigit = 0
        iRev = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            iRev = (iRev * 10) + iDigit

            iNo = iNo // 10

        return iRev

def main():

    iValue = 0
    iRet = 0
   
    print("Enter the number: ")
    iValue = int(input())

    digit = Digit()

    iRet = digit.Reverse(iValue)
    print("The reversed number is: ", iRet)

if __name__ == "__main__":
    main()