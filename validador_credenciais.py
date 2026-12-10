# Esse vai ser um sistema de autenticação simples

#Creating and requesting data user input from the user
username = str(input("Enter your name: "))
password = str(input("Enter yout password: "))
attempts = int(input("Enter the number of login attempts: "))

#Variables to store boolean values
valid_user = False
valid_password = False
valid_password = False

#Verifying whether the information aligns with the program's expectations
if len(username) >= 5:
    valid_user = True
    print(f"\nValid user: {valid_user}")

if len(password) >= 8:
    valid_password = True
    print(f"Valid password: {valid_password}")

if attempts <= 3:
    valid_attempts = True
    print(f"Allowed attempts: {valid_attempts}")

if valid_user and valid_password and valid_attempts:
    acess_authorized = True
    print(f"Access authorized: {acess_authorized}")








