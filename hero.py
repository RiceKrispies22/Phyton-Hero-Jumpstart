hero_name =input("Identify yourself, Hero: ")

secret_code = "Swift"

print("\n--- SECURITY CHECK ---")

guess =input("Enter the Secret Passcode: ")

if guess == secret_code:
    print("Access Granted. Systems online.")

print("ACCESS DENIED! Alarm sounding...")


print("\n--- EMERGENCY RE-ENTRY ---")

retry_guess = "" 

while retry_guess != secret_code:
    retry_guess = input("Try again... What is the code? ")
    
    if retry_guess == secret_code:
        print("Finally! You're in, " + hero_name + "!")
    else:
        print("Nope. Still locked out.")