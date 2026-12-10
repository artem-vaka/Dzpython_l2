
import pyotp
import qrcode


USER_EMAIL = "artemvaak9@gmail.com"
ISSUER_NAME = "My App Dz6"

SECRET = "JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP"

IMAGE_URL = None

def main() -> None:

    secret = SECRET

    totp = pyotp.TOTP(secret)


    print(f"Поточний код з комп'ютера: {totp.now()} (дійсний 30 сек)")

    if IMAGE_URL:
        uri = totp.provisioning_uri(name=USER_EMAIL, issuer_name=ISSUER_NAME, image=IMAGE_URL)
    else:
        uri = totp.provisioning_uri(name=USER_EMAIL, issuer_name=ISSUER_NAME)

    print(f"\nURI для телефона:\n{uri}\n")

    qr = qrcode.make(uri)
    qr.save("otp_qr.png")
    print("QR-код збережено у файл: otp_qr.png")
    print("Відскануйте його додатком:")
    print("\nВ додатку натисни '+' -> 'Сканувати QR-код' -> наведи на otp_qr.png")
    print(f"Має з'явитись запис: {ISSUER_NAME} : {USER_EMAIL} + 6 цифр, що міняються кожні 30 сек.\n")

    user_code = input("Введи 6-значний код З ТіЛіФОНА: ").strip()
    is_valid = totp.verify(user_code)

    print(f"Результат перевірки: {is_valid}")
    if is_valid:
        print("Успіх! Телефон і комп'ютер генерують однакові коди. Можеш фоткати екран телефона для ДЗ.")
    else:
        print("Не співпало. Можливі причини:")
        print(" - пройшло більше 30 секунд (спробуй свіжий код);")
        print(" - код введений з пробілом / не той акаунт в додатку;")
        print(" - секрет в коді змінився після сканування (не запускай скрипт заново до сканування).")


if __name__ == "__main__":
    main()
