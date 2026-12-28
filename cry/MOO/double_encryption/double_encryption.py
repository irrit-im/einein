import random
import string

WORD_LEN = 1
VALID_CHARS = (
    string.ascii_lowercase + string.ascii_uppercase + "0987654321 '_-:()\";!?.,"
)


def encrypt_list(words: list[list[int]], key: int, index: int) -> list[int | None]:
    """encrypts letters at a given index in all words using the key, and returns them as a list."""
    return [word[index] ^ key if index < len(word) else None for word in words]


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
        assert len(next_char_options) == 0, (
            f"there is no char that can validly decode all letters at index {i}"
        )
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


def encode_all(words: list[str], key: list[int]) -> list[list[int]]:
    return [encode_word(word, key) for word in words]


def decode_all(words: list[list[int]], key: list[int]) -> list[str]:
    return [decode_word(word, key) for word in words]


def test_random() -> None:
    plaintext = ["".join(random.choices(VALID_CHARS, k=WORD_LEN)) for _ in range(50)]
    # a = 15
    # plaintext = [a for a in VALID_CHARS[a : 40 + a]]
    actual_key = list(random.randbytes(WORD_LEN))
    ciphers = encode_all(plaintext, actual_key)
    key = get_key(ciphers)
    decoded = decode_all(ciphers, key)
    if key != actual_key:
        print(f"unmatched keys: {actual_key}, {key}")
        print(f"seed: {seed}")
        print(f"plaintext: {''.join(plaintext)}\ndecoded: {''.join(decoded)}")
        # print(f"different chars in plaintext: {len({word[0] for word in plaintext})}")
    # assert decoded == plaintext, (
    #     f"wrong decoding. original: {plaintext}\ndecoded: {decoded}"
    # )


if __name__ == "__main__":
    seed = random.randint(0, 100000000000000)
    # random.seed(seed)
    # for _ in range(1000):
    #     test_random()
    print("running")
    words = [
        "!",
        "'",
        ";",
        "=",
        "0",
        "=",
        "s",
        "!",
        "'",
        "6",
        ";",
        "s",
        "'",
        "2",
        "s",
        "'",
        "s",
        "6",
        " ",
        "7",
        "s",
        "s",
        ";",
        "s",
        "6",
        "2",
        "6",
        "<",
        "6",
        "'",
        "0",
        ":",
        "s",
        "0",
        "2",
        "'",
        "s",
        "s",
        "s",
        "s",
    ]
    key = get_key([[ord(l) for l in word] for word in words])
    print(decode_all([[ord(l) for l in word] for word in words], key))
    print(f"decoded, {key}")
