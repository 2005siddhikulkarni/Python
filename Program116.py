class Display:

    def Pattern(self, iNo):

        iCnt = 0

        for iCnt in range(1, iNo + 1):

            print("*", end = "\t")

        print()
        
def main():

   iValue = 0

   print("Enter the number: ")
   iValue = int(input())

   display = Display()
   display.Pattern(iValue)

if __name__ == "__main__":
    main()