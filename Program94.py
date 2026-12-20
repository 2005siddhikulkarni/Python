class Digit:

    def displayDigits(self, iNo):

        iDigit = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10
            iNo = iNo // 10
            print("Number is: ", iNo)

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    digit = Digit()
    digit.displayDigits(iValue)

if __name__ == "__main__":
    main()