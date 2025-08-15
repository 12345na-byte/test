user_name = input("Enter a user_name: ")


if len(user_name) > 12:
    print("Your username can't be more than 12")
elif not user_name.find(" ")== -1:
    print("Your Username can't  contain spaces ")
elif not user_name.isalpha():
    print("Your usename can't contain numbers")
else:
    print(f"Welcome 😊☀️  {user_name}")

