
import hashlib




#use python dict for hash table
password_db = {}

def hash_password(password):
    #convert password and hash it
    return hashlib.sha256(password.encode()).hexdigest()

def save_password(username, password):
    #Check for username in the dict
    if username in password_db:
        return f"Error: Username {username} is already taken."
    
    #Hash the password and save it 
    password_db[username] = hash_password(password)
    return f"Password saved for user: {username}"

def compare_password(username, password):
    #check if username actually exists or not
    if username not in password_db:
        return f"Error: Username '{username}' not found."
    


    #hash the password that user inputted and just compare to hash on file
    input_hash = hash_password(password)

    return input_hash == password_db[username]



def change_password(username, old_password, new_password):
    #check if username exists once again
    if username not in password_db:
        return f"Error: Username '{username}' not found."
        
    #check if password is right before they can change password

    if compare_password(username, old_password) is True:

        password_db[username] = hash_password(new_password)
        return "Password successfully changed."
    else:
        return "Error: Incorrect current password."




#driver code 
print(save_password("user1", "mypassword123"))


print(save_password("user1", "newpassword456"))
print(save_password("user2", "securepassword456"))

print(compare_password("user1", "mypassword123"))
print(compare_password("user1", "wrongpassword"))
print(compare_password("user3", "any_password"))