def Display(iNo):
    iCnt = 0

    for iCnt in range(iNo,0,-1):
        print(iCnt, end = "\t")

def main():
    iValue = 0

    print("Enter the frequency: ")
    iValue = int(input())

    Display(iValue)

if __name__ == "__main__":
    main()