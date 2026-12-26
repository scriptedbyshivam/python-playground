# Print first 25 prime number
primes = []  
num = 2      

while len(primes) < 25:
    divisors = []
   
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)
            

    if len(divisors) == 2:
        primes.append(num)
        
    num += 1 

print("First 25 prime numbers:", primes)
