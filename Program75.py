def CheckPerfect(iNo):

    iCnt = 0
    iSum = 0

    for iCnt in range(1,(iNo // 2) + 1):

        if((iNo % iCnt)== 0):

            iSum = iSum + iCnt

    if(iSum == iNo):
        print("It is a perfect number")

    else:
        print("It is not a perfect number")

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    CheckPerfect(iValue)

if __name__ == "__main__":
    main()