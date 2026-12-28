# Code

The idea behind the code: if A, B are plaintext words, then `(A^key)^(B^key)=A^B`. This means the knowing one word (or 1 letter) is enough to decrypt all other words at the corresponding index (`B=(A^key)^(B^key)^A`). Since we don't know any word, we can guess a character and test it (see if the other words are valid), and rule out options for keys. The more words we have the better chances this works (statistically), but _there is no guarantee this will work at all_ (oof). This also means that if the length of the messages varies, the final letters in the longer words may not decrypt properly. If there is more that one valid decryption (which there is), the code will return one of them. Alternativly, you could scan through all valid solutions and try to apply some algorithm to make a more educated guess between them.

Fun fact: if all characters are letters there is no way to tell apart uppercase and lowercase using this method (they start in an offset of 32 in the ascii table to they differ in exactly one bit)

# Syntax (ignore this unless you're me)

- `str` -> `bytes`: `s.encode("ascii")`
- `int` -> `bytes`: `int.to_bytes()`
- iterator over `bytes` generates `int`
- bytes: `bytes(list[int])` <-> list[int]: `[x for x in bytes]`
