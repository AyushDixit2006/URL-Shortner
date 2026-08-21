import secrets    # Python's secrets module generates random values suitable for security-sensitive situations.
import string         #This gives us predefined character sets.


def generate_short_code(length: int = 6) -> str:
    characters = string.ascii_letters + string.digits   # Thhis will gives a to z and A to Z ascii latters and numbers from 0 to 9 in thr form of string and generator automatically generate 6 characters like 'aB72xK'

    return "".join(
        secrets.choice(characters) # Selects one random character.
        for _ in range(length)  # With this loop it will select the random character 6 times.
    )

    #Finally retrun will join these random generated characters.