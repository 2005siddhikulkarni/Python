def main():

    iCnt = 0
    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    for iCnt in range(1,iValue + 1):
        print(iCnt, end = "\t")

if __name__ == "__main__":
    main()