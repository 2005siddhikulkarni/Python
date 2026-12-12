def DisplayFactors(iNo):

    iCnt = 0

    for iCnt in range(1,(iNo // 2) + 1):

        if((iNo % iCnt)== 0):

            print(iCnt, end = "\t")

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    DisplayFactors(iValue)

if __name__ == "__main__":
    main()