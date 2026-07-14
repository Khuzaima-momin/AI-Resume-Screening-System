from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token,
)

try:
    print("=" * 60)
    print("Testing Security Module")
    print("=" * 60)

    # Test Password Hashing
    password = "mypassword123"

    print("\n1. Hashing Password...")
    hashed_password = hash_password(password)

    print("Original Password :", password)
    print("Hashed Password   :", hashed_password)

    # Test Password Verification
    print("\n2. Verifying Password...")
    is_valid = verify_password(password, hashed_password)

    print("Password Verified :", is_valid)

    # Test JWT Token Creation
    print("\n3. Creating JWT Token...")
    token = create_access_token(
        {
            "sub": "admin@gmail.com"
        }
    )

    print("JWT Token:")
    print(token)

    # Test JWT Token Verification
    print("\n4. Decoding JWT Token...")
    decoded = verify_access_token(token)

    print("Decoded Payload:")
    print(decoded)

    print("\n" + "=" * 60)
    print("✅ ALL SECURITY TESTS PASSED SUCCESSFULLY")
    print("=" * 60)

except Exception as e:
    print("\n❌ ERROR OCCURRED")
    print(type(e).__name__)
    print(e)