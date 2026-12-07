def Display(iNo):
    iCnt = 0

    for iCnt in range(1,iNo + 1,2):
        print(iCnt, end = "\t")

    print()

def main():
    iValue = 0

    print("Enter the frequency: ")
    iValue = int(input())

    Display(iValue)

if __name__ == "__main__":
    main()