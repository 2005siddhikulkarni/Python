def displayDigits(iNo):

    iDigit = 0

    if(iNo < 0):

        iNo = -iNo

    while(iNo != 0):

        iDigit = iNo % 10

        print(iDigit, end = "\t")

        iNo = iNo // 10

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    displayDigits(iValue)

if __name__ == "__main__":
    main()