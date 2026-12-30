# Python program to find prime numbers in the interval from 1 to 10...

start, end = 1, 10
primes = []

for num in range(start, end + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            primes.append(num)

print(primes)