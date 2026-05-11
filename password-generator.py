import random

while True:
    chars = "abcdefghijklmnopqrstuvwxyz"
    chars1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    chars2 = "1234567890"
    chars3 = "!@#$"
    all_chars = chars 

    try:

        length = int(input("Enter your password lenth: "))
        if length < 1 :
            print("Erro please enter valid number")
            continue
    except:
        print("Erro please enter valid number")
        continue
    def some_choice(option):
        while True:
            up = input(f"Include {option}? y/n: ").lower()
            if up not in ("y", "n"):
                print("Error please enter y/n only....")
                continue
            return up
    
    upper = some_choice("uppercase")
    number = some_choice("numbers")
    Symbol = some_choice("symbols")
        
    password = ""
    if upper == "y":
        all_chars += chars1
    if number == "y":
        all_chars += chars2  
    if Symbol == "y":
        all_chars += chars3

    for i in range(length):
        password += random.choice(all_chars)
          
    print(f"\nGenerated Password: {password}")
    
    if length < 6:
        print("Password Strength: Weak")
    elif 6 <= length <= 10:
        print("Password Strength: Medium")
    else:
        print("Password Strength: Strong")

    while True:

        again = input("Do you wanna generate again? (y/n): ").lower()

        if again == "y":
            break

        elif again == "n":
            print("thank you for using our password generator")
            exit()

        else:
            print("Please enter y/n only")
            continue
    