import random

secret = random.randint(1, 10)
guess = int(input("1 ile 10 arasında bir sayı tahmin et: "))

if guess == secret:
    print("Bildin!")
else:
    print("Bilemedin. Sayi:", secret)
