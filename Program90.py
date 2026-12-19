def displayDigits():

    iNo = 175902

    while(iNo != 0):

        print("Digit is: ", (iNo % 10))
        iNo = iNo // 10
        print("Number is: ", iNo)

def main():

    displayDigits()

if __name__ == "__main__":
    main()