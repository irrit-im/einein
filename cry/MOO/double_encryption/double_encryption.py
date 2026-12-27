import random
import string

WORD_LEN = 3
VALID_CHARS = (
    string.ascii_lowercase + string.ascii_uppercase + "0987654321 '_-:()\";!?.,"
)
# cyphers[i] = xor(plaintexts[i], key)


# def generate_words(characters = VALID_CHARS) -> list[str]:
#     words = []
#     for i in range(40):
#         words.append(random.choice(characters))
#     return words


def xor_chars(a: str, b: str) -> int:
    return ord(a) ^ ord(b)


def encrypt_list(words: list[list[int]], key: int, index: int) -> list[int | None]:
    """encrypts letters at a given index in all words using the key, and returns them as a list."""
    return [word[index] ^ key if index < len(word) else None for word in words]
    # return [xor_chars(word[index], key) for word in words]


def validate(letters: list[int | None], legal: str = VALID_CHARS) -> bool:
    """validates that all letters are valid plaintext chars"""
    for letter in letters:
        if letter and chr(letter) not in legal:
            return False
    return True


def get_key_char(words: list[list[int]], index: int) -> list[int]:
    keys: list[int] = []
    for key in range(256):
        letters = encrypt_list(words, key, index)
        if validate(letters):
            keys.append(key)
    return keys


def get_key(words: list[list[int]]) -> list[int]:
    """note that the length of the returned key matches the length of the longest word"""
    longest = max([len(word) for word in words])
    assert longest == WORD_LEN, "wrong word size"
    key: list[int] = []
    for i in range(longest):
        next_char_options = get_key_char(words, i)
        # assert len(next_char_options) == 0, (
        #     f"there is no char that can validly decode all letters at index {i}"
        # )
        # assert len(next_char_options) > 1, (
        #     f"there is more than one char that can validly decode all letters at index {i}"
        # )
        key.append(next_char_options[0])
    return key


def encode_word(plaintext: str, key: list[int]) -> list[int]:
    """note: assumes the key is long enough"""
    encrypted = []
    for i in range(len(plaintext)):
        encrypted.append(ord(plaintext[i]) ^ key[i])
    return encrypted


def decode_word(encrypted: list[int], key: list[int]) -> str:
    """note: assumes the key is long enough"""
    return "".join([chr(encrypted[i] ^ key[i]) for i in range(len(encrypted))])
    # for i in range(WORD_LEN):
    # plaintext = plaintext.join(chr(encrypted[i] ^ key[i]))
    # return plaintext


def encode_all(words: list[str], key: list[int]) -> list[list[int]]:
    return [encode_word(word, key) for word in words]


def decode_all(words: list[list[int]], key: list[int]) -> list[str]:
    return [decode_word(word, key) for word in words]


# def test_random_ascii() -> None:
#     for _ in range(100):
#         key = chr(random.randbytes(1)[0])
#         letters = encrypt_list(list(random.choices(VALID_CHARS, k=40)), key, 0)
#         for _ in range(300):
#             new_key = chr(random.randbytes(1)[0])
#             if validate(encrypt_list(letters, new_key, 0)) and key != new_key:
#                 print(f"un-matching key passes decryption {key} {new_key}")
#     print("done")


if __name__ == "__main__":
    random.seed(500)
    PLAINTEXT = ["".join(random.choices(VALID_CHARS, k=WORD_LEN)) for _ in range(40)]
    actual_key = list(random.randbytes(WORD_LEN))
    ciphers = encode_all(PLAINTEXT, actual_key)
    key = get_key(ciphers)
    assert key == actual_key, f"unmatched keys: {actual_key}, {key}"
    decoded = decode_all(ciphers, key)
    assert decoded == PLAINTEXT, (
        f"wrong decoding. original: {PLAINTEXT}\ndecoded: {decoded}"
    )
