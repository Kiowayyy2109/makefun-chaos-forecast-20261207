# The 2027 Chaos Forecast Open — make.fun entry
# A program that writes one line (at most 140 characters) forecasting
# how chaotic the 2027 economic crisis will be.
import os

LINE = "By June 2027, the office coffee fund had a treasurer, two auditors, and a small emergency loan from the vending machine."

assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
