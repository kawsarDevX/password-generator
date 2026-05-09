import random

while True:
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$"
    try:

        length = int(input("Enter your password lenth: "))
        if length < 1 :
            print("Erro please enter valid number")
            continue
    except:
        print("Erro please enter valid number")
        continue
    
    password = ""
    for i in range(length):
        password += random.choice(chars)
    print("Password:", password)
    
    if length < 6:
        print("Weak")
    elif 6 <= length <= 10:
        print("Medium")
    else:
        print("Strong")
    
    again = (input("Do you wanna generate again? (y/n): ")).lower()
    if again == "n":
        print("thank you for using our password generator")
        break
    elif again == "y":
        continue
        
    else:
        print("you press wrong key")
        break

