class Digit:

    def displayOddDigits(iNo):

        iDigit = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            if((iDigit % 2) != 0):

                print("Odd : ", iDigit, end = "\t")

            else:

                print("Even : " , iDigit, end = "\t")

            iNo = iNo // 10

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    Digit.displayOddDigits(iValue)

if __name__ == "__main__":
    main()