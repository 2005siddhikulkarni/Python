
def display(iNo):
    iCnt = 0

    for iCnt in range(1, iNo + 1):
        print("-----------------------")
        print(iCnt, " Jay Ganesh.....")
        print("-----------------------")

def main():
    iValue = 0

    print("Enter the frequency: ")
    iValue = int(input())

    display(iValue)

if __name__ == "__main__":
    main()