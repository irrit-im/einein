# import random
import string

VALID_CHARS: bytes = (
    string.ascii_lowercase + string.ascii_uppercase + "0987654321 '_-:()\";!?.,"
).encode("ascii")


def xor(m1: bytes, m2: bytes) -> bytes:
    "Feel free to use it, you may read about zip() function"
    return bytes(x ^ y for x, y in zip(m1, m2))


def encrypt_list(words: list[bytes], key: bytes, index: int) -> list[bytes]:
    """encrypts letters at a given index in all words using the key, and returns them as a list."""
    return [xor(word[index : index + 1], key) for word in words]


def validate(letters: list[bytes], legal: bytes = VALID_CHARS) -> bool:
    """validates that all letters are valid plaintext chars"""
    for letter in letters:
        if letter not in legal:
            return False
    return True


def get_key_char(words: list[bytes], index: int) -> bytes:
    keys: bytes = b""
    for key in range(256):
        letters = encrypt_list(words, key.to_bytes(), index)
        if validate(letters):
            keys += key.to_bytes()
    if len(keys) > 1:
        print(f"there are {len(keys)} keys for index {index}")
    return keys


def get_key(words: list[bytes]) -> bytes:
    """note that the length of the returned key matches the length of the longest word"""
    longest = max([len(word) for word in words])
    key: bytes = b""
    for i in range(longest):
        next_char_options = get_key_char(words, i)
        assert len(next_char_options) != 0, (
            f"there is no char that can validly decode all letters at index {i}"
        )
        key += next_char_options[0].to_bytes()
        # validate
        for j in range(len(ciphers)):
            assert not key or (
                ciphers[j].startswith(
                    str(decode_word(xor(ciphers[j].encode("ascii"), key), key))
                )
            ), f"in loop failure at index {i}"
    return key


def encode_word(plaintext: str, key: bytes) -> bytes:
    """note: assumes the key is long enough"""
    return xor(plaintext.encode("ascii"), key)


def decode_word(encrypted: bytes, key: bytes) -> str:
    """note: assumes the key is long enough"""
    # return "".join([chr(encrypted[i] ^ key[i]) for i in range(len(encrypted))])
    return xor(encrypted, key).decode("ascii")


def encode_all(words: list[str], key: bytes) -> list[bytes]:
    return [encode_word(word, key) for word in words]


def decode_all(words: list[bytes], key: bytes) -> list[str]:
    return [decode_word(word, key) for word in words]


ciphers = [
    "j\x08!{sA/*dm\":|a\n<R2> Yxh*Fb+&9B-=n%'<?\x0ce\x067;ZE5l\x17=I3!inW$<!\x00#;!<",
    ".e':sS 7dT8(&a:!E8r2E&-eP'751C<#7c&&?M$:irXH \"8oY*1e8E37dM&*&g",
    "j\x11;0*\x006+6Ep=:$n%A2&eP1'5L'e*;Uo+n&09(C1v1=\x0cB$l:!V*(3+Da'*\x002'7=",
    "\",=2sS5<%N7,r.<iM8!1E&!*U1i11C):=&h=%E<v/'_Ta(:+Nb0e&O-*dW:=&i",
    '900=sN. 7E>:7on\x04Ror\x01U&;)E;e$5Sh;&&h-$R 51=^\x00.*s.\x00#-7#\x00"/(L6-n\x0e',
    '80=;:N&=h\x00\'!;"&iM 6 \x000:,L.6}th-o9";i,\x00\'?"~\x0cB$)56\x00(%+nW(:,\x00;(<-',
    '&<s4=Ya !C;er "=H.\'"Ht  \x00&,7tH)9+c)i;E7/e>MR&)s"U60$-H$`dm!:`i',
    "\x0e0!&?E8n3A#i&)''\x00 <!\x006$*N& s5N,o&\",i#E$$)+\x0cT6%0*\x001, nU2;%Ls(#&",
    "?+'u<Fa !C;er6& C)r&A9-eI,e%1R1o;0-/8Le76r_H$l ?E+0e=Oa#1C;i!/",
    "j-6'sT(#!\x003;3/''Ga=3E&h\"A0!6:\x00.*  -:a\x006&<;BGa#=oT-!e E(),B<;=g",
    'j\x11;0sd4<7L50!a&(Da3eS9))Lb6<:\x00+."/--md02)7U\x00 "7oI+d1&E(<dO#   ',
    "%+s!;E3+dW1:r/!iF(< Rt**Yb$=-W *<&fi\x19H v\x01'^S-)*<\x00-%!nE7+6Y'!''",
    "-e'=6Ya9%N$,6mn+U5r1H11eA.6<tH)+n\"h:(C731~\x0cA/(s;H -7nG3+%T6::i",
    ", 2'sW =dT8(&a=&M$0*D-h2O7)7tD!<-,>,?\x00,\"krxH$5s+I!*b:\x005&-N8i:!",
    "/<s6<U-*dB5( a'=\x00(4eA:1*N'e5;U&+n,==mA'90&\x0cT))s\x1fO10 <Son\tR gn\x19",
    "%1'0!\x006/7\x00\x1d;!on\rU3!)E-o6\x001,  E:cn!==mT-3<rDA%\"t;\x00(!1nF.<dS6?+;",
    "+)s,6A3=\x7f\x009'r'/*Tmr\x08R'fed77 8E1o>1-=(N!3!r_H$l7&D+c1nH 8!\x002i= ",
    "916'\x7f\x00#+'A%:7a&,Ra!,S -7\x00#+7tH-=n$'&)\r#97\x7fBO5$:!Ge,0=B   \x00$,<,",
    "j$ u&N\x05;6S<,+(=!\x00 !eI h2A1e#;S;&,/-i9Oe4 |\x0ct))s\x0bU77)+Y2n7H&-*,",
    "8 7u'Oa:,I>\"r6&(Ta&-Et& I%-1;R;o9,=%)\x0067<rEFa8;*\x00\x15+1:E3=dA!;'?",
    '/!s<=\x005&!\x00#= $+=\x0ea\x06-Et\x0c0R1)6-Sh$ &?i9H$"e&DEa\x1c<;T 66nH *dAs:#(',
    "&)s&<Nmn0O?er#;=\x005: Yt $Db+6\"E:o+5-'mS 3+rDI,bs\x1bH,7e,O8n3A i/'",
    "%1;0!\x00&!+Dp;7 =&Na4*Rt# E2,=3\x00<'+c\x18&9T $6rMW 5hoT-!<nD(**\x07'i9(",
    "$1s\x11&D-+=\x00= *( .\x006;1Ht)eC*,?0\x00$&%&h=%A1xe\x05DE/l\x1e=\x0ee%+*\x00\x0c<7\x0es\r;;",
    '9)6,sW.%!\x00%9r. iT)7eD!$)\x0cb"!5Yh\x1b;&;-,Ye90 \x0cS5#!6\x0060$<T2bdT;,<,',
    "j22&sN.:,I>.r ,&U5r1H1h&L-07-\x00;$7c'<9S,2 rXOa?&(G 71nT)/0\x00 =<(",
    '$"6u2N%n)Y#=73\'&U2r1H=&"Sb2<!L,o=,\'\'mB v-3\\P$":!Ge%)"\x00.8!Rs=&,',
    "j&< =T37j\x00\x1d;|a\n<R2> Yt 0M/ 7tA;o&&h9$C.3!rCU5l;&Se)*=Ta,+R:')i",
    '>,6u5O3n3O""~a/\'Da\x1f7Szh\x01U06?1Yh(!0; =E!v$%MYa$2?P,(<nA2n7H6i9;',
    "/6'96Da/dS3;7 # N&r\x01U0$ Yb,= Oh''0h!$G-v&:MI3bs\x01O+!e!Fa:,E>i &",
    '>,007\x00 n(A".7mn=A6<<\x00;?)\x00$)& T-=n3):9\x001> r[I/(<8\x0ee\x051nH ""\x00#(==',
    "j :2;Tmn\tR~i\x164<:L$+eP=+.E&e&$\x00 &=c*;$E#5$!I\x0ca<6,K  e\x03R2`dd&;=%",
    "/<s:=\x005&!\x003!7$%e\x00 <!\x00 :,E&e';\x00#&=0h\r8D)3<rKO.(~-Y d';Ta#-S ,*e",
    '( 04&S$n\x00U4%78n>A2r+O#h-A4,=3\x00)o:"&=?U(v$<H\x005$! W,*"nH(=dC6;+(',
    "&e2!sT)+dW1%>2`i\x00c\x1e,T $ \x006<81\x0cjo-+';9L 2e\x1f^\x0ea\x08&=S)!<nA2n,Es%+/",
    ">e'=6\x00)!1S5gr\t+iG.&eI:<*\x00*, tC)=n\"&-mB$5.7H\x00.9'oO#d+;M#+6\x005&;;",
    'm6s1!I7+j\x00\x19=r6/:\x00.<eT<-eC-7=1Rh (c<!(\x006"77ITa8;.Te, nN.:-C6-n=',
    '" s3:R2:dS9.<a!/\x002=(E  ,N%e#1C=#\'":i`\x00$v&3X\x003)2+I+#e/\x00,/4\x0es\x0f!;',
    "j$s&6C.  \x0cp\x04 on\rU3!)E-h!I&+t \x00:*//!3(\x002>$&\x0cH$l;.De7 +NacdT;, i",
    "\" s?6R*+ \x008 !a&,A%r$R;=+Db1<tL' %c).,I+xe\x06DE3)s8A6d$nT ,&Ys*/=",
]


if __name__ == "__main__":
    bytes_ciphers: list[bytes] = [word.encode("ascii") for word in ciphers]
    key = get_key(bytes_ciphers)
    decoded = decode_all(bytes_ciphers, key)
    print(decoded)
    for i in range(len(ciphers)):
        assert xor(decoded[i].encode("ascii"), key) == ciphers[i].encode("ascii"), (
            f"decoded: {len(decoded[i])}, {i}"
        )
