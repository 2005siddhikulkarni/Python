class Iteration:

    def display(iNo):

        iCnt = 0

        for iCnt in range(1,iNo + 1):
            print(iCnt , end = "\t")

def main():
    iValue = 0

    print("Enter the frequnecy: ")
    iValue = int(input())

    Iteration.display(iValue)

if __name__ == "__main__":
    main()