#WAP which accepts one number and prints sum of digits.
def DigiSum():
    n = int(input("Input: "))
    sum = 0

    while n > 0:
        sum += n % 10  # extract last digit
        n //= 10       # remove last digit

    print("Output",sum)

def main():
    DigiSum()

if __name__ == "__main__":
    main()

    


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-11>python Assignment-11-Q-3.py
#Input: 123
#Output: 6