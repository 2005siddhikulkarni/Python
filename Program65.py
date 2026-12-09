def CheckDivisible(iNo):

    if((iNo % 3)== 0):

        if((iNo % 5)== 0):
            print("It is divisible")

        else:
            print("It is not divisible")

    else:
        print("It is not divisible")

def main():

    iValue = 0

    print("Enter the number: ")
    iValue = int(input())

    CheckDivisible(iValue)

if __name__ == "__main__":
    main()