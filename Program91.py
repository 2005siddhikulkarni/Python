class Digit:

    def displayDigits():

        iNo = 9795
        iDigit = 0

        while(iNo != 0):

            iDigit = iNo % 10
            iNo = iNo // 10
            print("Number is: ", iNo)

def main():

    Digit.displayDigits()

if __name__ == "__main__":
    main()