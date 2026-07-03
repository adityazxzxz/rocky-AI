import re

# ======================================================
# Kamus kata yang sering muncul
# ======================================================

WORDS = {

    "halo": "haa-lo",
    "hai": "haai",

    "selamat": "s'la-mat",
    "pagi": "paa-gee",
    "siang": "see-ang",
    "sore": "so-re",
    "malam": "maa-lam",

    "terima": "t'ri-maa",
    "kasih": "kaa-seh",

    "saya": "saa-yaa",
    "aku": "aa-ku",
    "anda": "an-daa",
    "kamu": "kaa-mu",

    "adalah": "a-da-lah",
    "nama": "naa-maa",
    "rocky": "rokii",

    "apa": "a-paa",
    "kabar": "kaa-baar",

    "baik": "baa-ik",

    "ya": "yaa",
    "tidak": "tee-daak",

    "silakan": "si-laa-kan",

}

# ======================================================
# Huruf
# ======================================================

LETTER = {

    "a":"a",

    "b":"b",

    "c":"ch",

    "d":"d",

    "e":"eh",

    "f":"f",

    "g":"g",

    "h":"h",

    "i":"ee",

    "j":"j",

    "k":"k",

    "l":"l",

    "m":"m",

    "n":"n",

    "o":"o",

    "p":"p",

    "q":"q",

    "r":"r",

    "s":"s",

    "t":"t",

    "u":"oo",

    "v":"v",

    "w":"w",

    "x":"x",

    "y":"y",

    "z":"z",

}

# ======================================================
# Angka
# ======================================================

DIGITS = {
    "0":"nol",
    "1":"satu",
    "2":"dua",
    "3":"tiga",
    "4":"empat",
    "5":"lima",
    "6":"enam",
    "7":"tujuh",
    "8":"delapan",
    "9":"sembilan",
}

# ======================================================

def normalize(text: str):

    text = text.lower()

    # angka per digit dulu
    for k, v in DIGITS.items():
        text = text.replace(k, " " + v + " ")

    words = []

    for word in text.split():

        if word in WORDS:

            words.append(
                WORDS[word]
            )

            continue

        # ng
        word = word.replace("ng", "ŋ")

        # ny
        word = word.replace("ny", "ñ")

        # sy
        word = word.replace("sy", "sh")

        # kh
        word = word.replace("kh", "k")

        # vokal panjang

        word = word.replace("ai", "aai")
        word = word.replace("au", "aau")
        word = word.replace("oi", "ooi")

        # e pepet lebih jelas

        word = word.replace("e", "eh")

        # kembalikan

        word = word.replace("ŋ", "ng")
        word = word.replace("ñ", "ny")

        words.append(word)

    text = " ".join(words)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


if __name__ == "__main__":

    while True:

        s = input("> ")

        if not s:

            break

        print()
        print(normalize(s))
        print()