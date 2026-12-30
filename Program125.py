#
#   Input : 4
#   Output : -4  -3   -2   -1  0    1   2   3   4 
#

class Printing:

    def Pattern(self, iNo):

        iCnt = 0

        for iCnt in range(-iNo, 1):

            print(iCnt, end = "\t")

        for iCnt in range(1, iNo + 1):
        
            print(iCnt, end = "\t")



def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    printing = Printing()
    printing.Pattern(iValue)

if __name__ == "__main__":
    main()