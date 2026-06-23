import hashlib
import time
target_hash=input('what is the target hash').strip()
print (target_hash)
start=time.time()
found=False



#try every float fron 00.00 to 99.99in steps of 0.01
for i in range (10000):
    number=f'{i/100:05.2f}'
    guess_hash=hashlib.sha512(number.encode()).hexdigest()
    if guess_hash==target_hash:
        print(number)
        found=True
        break
    
    
    
if not found:
    print(guess_hash)