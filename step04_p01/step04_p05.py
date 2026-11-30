PASSWORD = "python123"

while True:
    guess = input("Enter the password: ")
    if guess == PASSWORD:
        print("Access granted!")
        
    print("Try again!")