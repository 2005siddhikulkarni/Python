def CheckPrime(iNo):

    iCnt = 0
    iSum = 0

    for iCnt in range(1, (iNo // 2) + 1):
        if((iNo % iCnt)== 0):
            iSum = iSum + iCnt

    if(iSum == 1):
        print("It is a prime number")

    else:
        print("It is not a prime number")

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    CheckPrime(iValue)

if __name__ == "__main__":
    main()