import pytest
from services.auth_service import auth_service
from jose import jwt
from services.auth_service import SECRET_KEY, ALGORITHM

def test_password_hashing():
    password = "smart_secure_password"
    hashed = auth_service.get_password_hash(password)
    assert hashed != password
    assert auth_service.verify_password(password, hashed) is True
    assert auth_service.verify_password("wrong_password", hashed) is False

def test_create_access_token():
    data = {"sub": "testuser"}
    token = auth_service.create_access_token(data)
    
    # Verify token
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    assert payload.get("sub") == "testuser"
    assert "exp" in payload
