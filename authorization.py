from main import load_key
from cryptography.fernet import Fernet


def authorization(user_login, user_password, fern):
    with open("passwords.txt", "r") as f:
        for line in f:
            auth_line = line.strip()
            login, password = auth_line.split("|")
            if user_login == login and user_password == fern.decrypt(password.encode()).decode():
                print('Вы авторизованы!')
                return True
            else:
                print('Пользователь не найден. Неверный логин или пароль.')
                return False


def main():
    key = load_key()
    fern = Fernet(key)
    while True:
        user_login = input('Введите логин: ')
        user_password = input('Введите пароль: ')
        if authorization(user_login, user_password, fern):
            break


if __name__ == '__main__':
    main()
    