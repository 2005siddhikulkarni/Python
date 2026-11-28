class Min:
    def Minimum(iNo1, iNo2, iNo3, iNo4):
        if((iNo1 < iNo2) and (iNo1 < iNo3) and (iNo1 < iNo4)):
            return iNo1

        elif((iNo2 < iNo1) and (iNo2 < iNo3) and (iNo2 < iNo4)):
            return iNo2

        elif((iNo3 < iNo1) and (iNo3 < iNo2) and (iNo3 < iNo4)):
                    return iNo3

        else:
            return iNo4

def main():
    iValue1 = 0
    iValue2 = 0
    iValue3 = 0
    iValue4 = 0
    iResult = 0

    print("Enter the first number: ")
    iValue1 = int(input())

    print("Enter the second number: ")
    iValue2 = int(input())

    print("Enter the third number: ")
    iValue3 = int(input())

    print("Enter the fourth number: ")
    iValue4 = int(input())

    iResult = Min.Minimum(iValue1, iValue2, iValue3, iValue4)
    print("Minimum is: ",iResult)

if __name__ == "__main__":
    main()