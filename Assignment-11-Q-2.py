#WAP which accepts one number and prints count of digits in that number.

def countDigits(n):
    if n == 0:
        return 1

    n = abs(n)
    count = 0

    # Remove one digit at a time
    while n > 0:
        n //= 10
        count += 1

    return count


if __name__ == "__main__":
    n = int(input("Enter the number: "))

    print("No. of Digits:",countDigits(n))



#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-11>python Assignment-11-Q-2.py
#Enter the number: 345665656
#No. of Digits: 9
