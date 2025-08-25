import os
from  cryptography.fernet import Fernet


def write_key():
    with open("key.key", "wb") as f:
        f.write(Fernet.generate_key())

      
def load_key():
    with open("key.key", "rb") as f:
        key = f.read()
    return key


def add(fern):
    login = input('Введите логин: ')
    password = input('Введите пароль: ')
    with open("passwords.txt", "w") as f:
        f.write(f"{login}|{fern.encrypt(password.encode()).decode()}\n")


def view(fern):
    with open("passwords.txt", "r") as f:
        for line in f:
            auth_line = line.strip()
            login, password = auth_line.split("|")
            print(f"Логин: {login} | пароль: {fern.decrypt(password.encode()).decode()}")


def main():
    if not os.path.exists('key.key'): 
        write_key()
    key = load_key()
    fern = Fernet(key)
    while True:
        action = int(input("""Выберите действие: 
1. создать новый логин и пароль 
2. посмотреть  уже существующие
3. выйти
Ваш выбор: """))
        if action == 1:
            add(fern)
        elif action == 2:
            view(fern)
        elif action == 3:
            break
        else:
            print("Ваш запрос не выполнен. Введите номер одной из предложенных команд.")  
            continue      


if __name__ == '__main__':
    main()
    