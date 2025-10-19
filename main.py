import random


symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
lensimbols = int(input('Какое количество символов вам нужно в пароле?'))
password = ''

for i in range(lensimbols): 
    password += random.choice(symbols)
print(password)
