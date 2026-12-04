class Iteration:

    def display(self, iNo):

        iCnt = 0

        for iCnt in range(1,iNo + 1):
            print(iCnt,"\t * ", end = "\t")

def main():
    iValue = 0

    print("Enter the frequnecy: ")
    iValue = int(input())

    iteration = Iteration()

    iteration.display(iValue)

if __name__ == "__main__":
    main()