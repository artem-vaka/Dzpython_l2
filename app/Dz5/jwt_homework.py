"""Домашка: JWT - створити і запустити. Заміни 2 значення під себе."""
import time
from datetime import datetime, timedelta, timezone
import jwt  # PyJWT : pip install PyJWT


MY_SURNAME = "Петренко"
MY_GROUP = "TEENS-2-01"
MY_SUBJECT = "user-45"

JWT_SECRET = "my-super-secret-key-12345-for-teens-level2-xyz"
ALGORITHM = "HS256"


def create_jwt(subject: str, payload: dict, lifetime_sec: int = 500) -> str:

    base_payload = {
        "sub": str(subject),
        "iat": datetime.now(timezone.utc),
        "exp": datetime.now(timezone.utc) + timedelta(seconds=lifetime_sec),
    }
    final_payload = payload | base_payload
    return jwt.encode(final_payload, JWT_SECRET, algorithm=ALGORITHM)


def extract_jwt(token: str) -> dict:

    return jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])


def my_payload() -> dict:
    return {
        "surname": MY_SURNAME,
        "group": MY_GROUP,
        "user_name": "Василь",
        "age": 18,
        "admin": False,
    }


def case_success():
    print("\n=== 1. УСПІШНО: створили і декодували ===")
    token = create_jwt(MY_SUBJECT, my_payload(), lifetime_sec=500)
    print("TOKEN:", token)
    data = extract_jwt(token)
    print("DECODED:", data)
    print("OK - все пройшло штатно")
    return token


def case_expired():
    print("\n=== 2. ПОМИЛКА ПРОСРОЧЕННЯ (ExpiredSignatureError) ===")
    token = create_jwt(MY_SUBJECT, my_payload(), lifetime_sec=2)
    print("TOKEN:", token)
    print("sleep 3 сек... токен живе тільки 2 сек")
    time.sleep(3)
    data = extract_jwt(token)  # тут впаде
    print(data)


def case_bad_signature():
    print("\n=== 3. ПОМИЛКА ПІДПИСУ (InvalidSignatureError) ===")
    token = create_jwt(MY_SUBJECT, my_payload(), lifetime_sec=500)
    print("TOKEN:", token)
    print("Пробуємо декодувати ЧУЖИМ ключем...")
    data = jwt.decode(token, "WRONG-SECRET-KEY", algorithms=[ALGORITHM])
    print(data)


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "success"
    if mode == "success":
        case_success()
    elif mode == "expired":
        case_expired()
    elif mode == "bad":
        case_bad_signature()
    elif mode == "all":
        case_success()
        print("\n" + "="*60)
        try:
            case_expired()
        except jwt.ExpiredSignatureError as e:
            print(f"ОЧІКУВАНА ПОМИЛКА: ExpiredSignatureError: {e}")
        print("\n" + "="*60)
        try:
            case_bad_signature()
        except jwt.InvalidSignatureError as e:
            print(f"ОЧІКУВАНА ПОМИЛКА: InvalidSignatureError: {e}")
    else:
        print("Використання: python jwt_homework.py [success|expired|bad|all]")
