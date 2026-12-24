def countDigits(iNo):

    iCount = 0

    if(iNo < 0):
        
        iNo = -iNo

    while(iNo != 0):

        iCount = iCount + 1

        iNo = iNo // 10

    return iCount

def sumDigits(iNo):

    iDigit = 0
    iSum = 0

    if(iNo < 0):
    
        iNo = -iNo

    while(iNo != 0):

        iDigit = iNo % 10

        iSum = iSum + iDigit

        iNo = iNo // 10

    return iSum

def avgDigits(iNo):

    iSum = 0
    iCount = 0
    fAvg = 0.0

    if(iNo < 0):

        iNo = -iNo

    iSum = sumDigits(iNo)
    iCount = countDigits(iNo)

    fAvg = iSum / iCount

    return fAvg

def main():

    iValue = 0
    fRet = 0.0

    print("Enter the number: ")
    iValue = int(input())

    fRet = avgDigits(iValue)
    print("Average of digits in the number is: ", fRet)

if __name__ == "__main__":
    main()