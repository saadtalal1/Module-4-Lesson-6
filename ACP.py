import random
import string

length = 12

characters = string.ascii_letters + string.digits

password = ''.join(random.choices(characters, k=length))

print("Your random password is: ",password)