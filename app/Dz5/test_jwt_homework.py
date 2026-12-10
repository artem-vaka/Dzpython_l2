
import time
import jwt
import pytest
from jwt_homework import create_jwt, extract_jwt, MY_SUBJECT, my_payload


def test_create():
    token = create_jwt(MY_SUBJECT, my_payload())
    assert token  # не пустий
    assert isinstance(token, str)


def test_success():
    payload = my_payload()
    subject = MY_SUBJECT
    token = create_jwt(subject, payload)
    data = extract_jwt(token)
    assert data["surname"] == payload["surname"]
    assert data["group"] == payload["group"]
    assert data["sub"] == str(subject)


def test_expired():
    token = create_jwt(MY_SUBJECT, my_payload(), lifetime_sec=1)
    time.sleep(2)
    with pytest.raises(jwt.ExpiredSignatureError):
        extract_jwt(token)


def test_bad_signature():
    token = create_jwt(MY_SUBJECT, my_payload())
    with pytest.raises(jwt.InvalidSignatureError):
        jwt.decode(token, "WRONG-SECRET-KEY-FOR-TEST-1234567890", algorithms=["HS256"])
