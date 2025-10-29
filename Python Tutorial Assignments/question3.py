# Write a function validate_password(password) that checks:

# • At least 8 characters long
# • Contains at least one uppercase letter
# • Contains at least one lowercase letter
# • Contains at least one digit

# Return True if all conditions met, False otherwise
def validate_password(password):
    if len(password) < 8:
        return False, "password must be 8 digit"

    if not any(char.isupper() for char in password):
        return False, "password must contain uppercase"
    if not any(char.islower() for char in password):
        return False, "password must contain lowercase"
    if not any(char.isalnum() for char in password):
        return False, "password must contain digit"
    else:
        return True
        

password = "Hello123"
print(validate_password(password))

