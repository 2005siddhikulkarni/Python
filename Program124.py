#
#   Input : 4
#   Output : -4  -3   -2   -1  0  
#

class Printing:

    def Pattern(iNo):

        iCnt = 0

        for iCnt in range(-iNo, 1):

            print(iCnt, end = "\t")



def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    Printing.Pattern(iValue)

if __name__ == "__main__":
    main()