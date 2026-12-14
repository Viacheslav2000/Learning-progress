# password = 'password123'
# password = 'pass'
# password = '12345678'
password = 'Password123'

Password_verification = f"{password} is your password." if (len(password) >= 8) and (any(char.isdigit(
) for char in password)) and (any(char.isupper() for char in password)) else "Password is not valid."


print(Password_verification)
