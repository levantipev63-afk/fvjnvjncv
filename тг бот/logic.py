import random

def gen_pass(len_password):
    symbols = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    if len_password < 8:
        len_password = 8
    password = ""

    for i in range(len_password):
        password += random.choice(symbols)

    return(password)
