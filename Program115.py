class Display:

    def Pattern(iNo):

        iCnt = 0

        for iCnt in range(1, iNo + 1):

            print("*", end = "\t")
        
def main():

   Display.Pattern(7)

if __name__ == "__main__":
    main()