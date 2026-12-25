#WAP which accepts one number and check whether it is palindrome or not.

def PalNum():
    num = int(input("Enter a number: "))
    original = num
    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10

    if original == reversed_num:
        print(f"{original} is a palindrome.")
    else:
        print(f"{original} is not a palindrome.")

def main():
    PalNum()

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-11>python Assignment-11-Q-5X.py
#Enter a number: 121
#121 is a palindrome.
