class Digit:

    def displayEvenDigits(iNo):

        iDigit = 0

        if(iNo < 0):

            iNo = -iNo

        while(iNo != 0):

            iDigit = iNo % 10

            if((iDigit % 2) == 0):

                print(iDigit, end = "\t")

            iNo = iNo // 10

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    Digit.displayEvenDigits(iValue)

if __name__ == "__main__":
    main()