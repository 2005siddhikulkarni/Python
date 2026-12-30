#
#   Input : 4
#   Output : -4  -3   -2   -1    
#

def Pattern(iNo):

    for iCnt in range(-iNo, 0):

        print(iCnt, end = "\t")

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    Pattern(iValue)

if __name__ == "__main__":
    main()