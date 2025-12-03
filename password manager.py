
    import json
    import os
    from cryptography.fernet import Fernet
    import getpass

KEY_FILE = 'secret.key'
DATA_FILE = 'passwords.json'
def load_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE,'rb') as file:
            return file.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE,'wb') as file:
            file.write(key)
        return key
key = load_key()
fernet = Fernet(key)

def load_passwords():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE,'r') as file:
            return json.load(file)
    return {}
def save_passwords(passwords):
    with open(DATA_FILE,'w') as file:
        json.dump(passwords,file,indent = 4)

def add_password(passwords):
    account = input('Enter a account name: ')
    username = input('Enter username/email: ')
    password = input('Enter password: ')
    encrypted_password = fernet.encrypt(password.encode()).decode()
    passwords[account] = {'username':username,'password':encrypted_password}
    save_passwords(passwords)
    print(f'password for {account} added succcessfully!')
def view_password(passwords):
    account = input('Enter account name to view: ')
    if account in passwords:
        username = passwords[account]['username']
        encrypted_password = passwords[account]['password']
        decrypted_password = fernet.decrypt(encrypted_password.encode()).decode()
        print(f'Account:{account} Username:{username} password{decrypted_password}')
    else:
        print(f'No password for {account}.')

def delete_password(passwords):
    account = input('Enter account name to delete: ')
    if account in passwords:
        passwords.pop(account)
        save_passwords(passwords)
        print(f'password for {account} deleted successfully!')
    else:
        print(f'No pasword found for {account}.')
def main():
    passwords = load_passwords()
    while True:
        print('===Password Manager===')
        print('1.Add password')
        print('2.View password')
        print('3.Delete password')
        print('4.Exit!')
        choice = input('Enter an option: ')
        if choice == '1':
            add_password(passwords)
        elif choice == '2':
            view_password(passwords)
        elif choice == '3':
            delete_password(passwords)
        elif choice == '4':
            print('GoodBye!')
        else:
            print('Invalid choice! Try again.')
if __name__ == '__main__':
    main()


