#WAP which accepts one number and checks whether it is prime or not.

def PrimeNumber():
    n = int(input("Input:"))
    if n <= 1:
        print(False)
    else:
        prime = True
        print("Prime")

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            prime = False
            print("Not Prime")
            break
    #print(prime)

def main():
    PrimeNumber()

if __name__=="__main__":
    main()