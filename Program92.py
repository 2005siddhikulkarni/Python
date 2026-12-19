class Digit:

    def displayDigits(self, iNo):

        iDigit = 0

        while(iNo != 0):

            iDigit = iNo % 10
            iNo = iNo // 10
            print("Number is: ", iNo)

def main():

    digit = Digit()
    digit.displayDigits(9752)

if __name__ == "__main__":
    main()