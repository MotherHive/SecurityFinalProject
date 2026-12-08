import gzip
from pathlib import Path
from unicodedata import normalize


with gzip.open(Path(__file__).resolve().with_name("common-passwords.txt.gz"), "rt", encoding="utf-8") as file:
    BLOCKED_PASSWORDS = {
        normalize("NFC", line.rstrip("\r\n"))
        for line in file
    }
