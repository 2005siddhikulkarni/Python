class Iteration:

    def display(iNo):
        iCnt = 0

        iCnt = 1
        while(iCnt <= iNo):
            print("Jay Ganesh...")

            iCnt += 1

def main():
    iValue = 0

    print("Enter the frequency: ")
    iValue = int(input()) 

    Iteration.display(iValue)

if __name__ == "__main__":
    main()