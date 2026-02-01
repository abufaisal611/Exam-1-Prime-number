

def prime_confirmation(n):
    #number checking: if prime or not
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1 ):
        if n%i==0:
            return False
    return True

def generate_prime_list(x):
    #generating list of prime number
    primes=[]
    for y in range(2, x+1):
        if prime_confirmation(y):
            primes.append(y)
    return primes

def main():
    try:#used to avoid value error

        n=int(input("Enter a positive integer number: "))
        if n<2:
            print('no prime number') #as 1 is not a prime number so starting from 2
        else:
            primes=generate_prime_list(n)
            if primes:
                print(f"Prime numbers up to {n}: {', '.join(str(p) for p in primes)}")

            else:
                print("No prime numbers found.")
    
    except ValueError:
        print("Invalid input. Please enter a positive integer.")


main()

