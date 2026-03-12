from cryptography.fernet import Fernet

#cryptography doesn't work yet

master_pwd = input('what is your master password? ')

def add():
    name = input('add your name? ')
    pwd = input('add your password? ')

    with open('passwords.txt' , 'a') as f:
        f.write(name + '|' + pwd + '\n')

       # f.write(name + '|' + str(Fernet.encrypt(pwd.encode()).decode()) + '\n')

def view():
    with open ('passwords.txt' , 'r') as f:
        for line in f.readlines():
            print(line.rstrip())

        data = line.rstrip()
        user, passw = data.split ('|')

        print('users: ' , user , '| passwords: ' , passw)
        #print('user: ' , user , '| passwords: ' , str(Fernet.decrypt(passw.encode()).decode()))

def write_key():
    key = Fernet.generate_key()
    with open ('key.key', 'wb') as key_file:
        key_file.write(key)
    
    key = load_key() + master_pwd.encode
    fer = Fernet(key)

def load_key():
    file = open('key.key', 'rb')
    Key = file.read()
    file.close()
    return Key


while True:
    mode = input('would you like view the existing passwords or add a new password (view, add) or type q to quit? ')
    if mode == 'q':
        break
    if mode == 'view':
        view()
    elif mode == 'add':
        add()
    else:
        print('invalid mode')
        continue