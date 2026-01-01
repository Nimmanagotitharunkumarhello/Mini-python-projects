#Random Password Generator

#'A'-'Z','a'-'z','0'-'9','!@#$%^&*()_+{}|:<>?-=[]\;',./`~

import random
import string

charvalue=string.ascii_letters + string.digits + string.punctuation
pawword= ""

length = int(input("Enter the length of the password: "))

for i in range(length):
    pawword += random.choice(charvalue)

print("Your Random Password is: ", pawword)
 
