#WAP which accepts one number and prints reverse of that number.

def RevNum():
    n = int(input("Input:"))
    rev = 0

    while n > 0:
        d = n % 10
        rev = rev * 10 + d
        n //= 10

    print("Output",rev)

def main():
    RevNum()

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-11>python Assignment-11-Q-4.py
#Input:123
#Output 321
