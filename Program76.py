def CheckPerfect(iNo):
    iCnt = 0
    iSum = 0

    for iCnt in range(1,(iNo// 2) + 1):
        if((iNo % iCnt)== 0):
            iSum = iSum + iCnt

    if(iNo == iSum):
        return True

    else:
        return False

def main():
    iValue = 0
    bRet = False

    print("Enter the number: ")
    iValue = int(input())

    bRet = CheckPerfect(iValue)

    if(bRet == True):
        print("It is a perfect number")

    else:
        print("It is not a perfect number")

if __name__ == "__main__":
    main()