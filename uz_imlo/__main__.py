"""Matnni tekislash: python -m uz_imlo [--lotin] < kirish.txt > chiqish.txt"""

import argparse
import sys

from . import apostrof, kirill_lotin


def main() -> None:
    tahlil = argparse.ArgumentParser(prog="uz-imlo", description="Oʻzbek matnida apostroflarni tekislash")
    tahlil.add_argument("--lotin", action="store_true", help="avval kirilldan lotinga oʻgirish")
    arg = tahlil.parse_args()
    for oqim in (sys.stdin, sys.stdout):
        if hasattr(oqim, "reconfigure"):
            oqim.reconfigure(encoding="utf-8")
    matn = sys.stdin.read()
    sys.stdout.write(apostrof(kirill_lotin(matn) if arg.lotin else matn))


if __name__ == "__main__":
    main()
