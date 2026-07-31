from passlib.context import CryptContext


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


password = "MySecretPassword123"


hashed_password = pwd_context.hash(password)

print("Hashed password:")
print(hashed_password)


correct_attempt = "MySecretPassword123"

wrong_attempt = "WrongPassword"


print("\nCorrect password check:")
print(
    pwd_context.verify(
        correct_attempt,
        hashed_password
    )
)


print("\nWrong password check:")
print(
    pwd_context.verify(
        wrong_attempt,
        hashed_password
    )
)