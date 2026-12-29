#
#  
#    Input : 4
#   Output : 1  *   2   *   3   *   4   *
#

class Printf:

    def Pattern(iNo):

        iCnt = 0

        for iCnt in range(1, iNo + 1):

            print(iCnt , "\t * ", end = "\t")


def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    Printf.Pattern(iValue)

if __name__ == "__main__":

    main()