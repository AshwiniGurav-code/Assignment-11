#WAP which accepts one number and check whether it is palindrome or not.

def PalNum():
    num = input("Enter a number: ")

    if num == num[::-1]:
        print(f"{num} is a palindrome.")
    else:
        print(f"{num} is not a palindrome.")

def main():
    PalNum()

if __name__ == "__main__":
    main()


#OUTPUT
#C:\Users\Win-10\Desktop\Python\Assignment-11>python Assignment-11-Q-5.py
#Enter a number: 121
#121 is a palindrome.