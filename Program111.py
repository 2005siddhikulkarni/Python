class Digit:

    def checkPalindrome(self, iNo):

        iDigit = 0
        iRev = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            iRev = (iRev * 10) + iDigit

            iNo = iNo // 10

        if(iRev == iNo):   # issue because iNo becomes 0 after the while loop

            return True

        else:

            return False

def main():

    iValue = 0
    iRet = 0
   
    print("Enter the number: ")
    iValue = int(input())

    digit = Digit()

    iRet = digit.checkPalindrome(iValue)

    if(iRet == True):

        print(iValue, " is palindrome")

    else:

        print(iValue, " is not a palindrome")
    
if __name__ == "__main__":
    main()