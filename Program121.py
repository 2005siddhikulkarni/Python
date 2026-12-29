#
#  
#     Input : 4
#     Output : 0  1   2   3   4 
#

class Printf:

    def Pattern(self, iNo):

        iCnt = 0

        for iCnt in range(0, iNo + 1):

            print(iCnt, end = "\t")


def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    printf = Printf()
    printf.Pattern(iValue)

if __name__ == "__main__":

    main()