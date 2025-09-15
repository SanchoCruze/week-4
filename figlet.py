import sys
import random
from pyfiglet import Figlet

def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    if len(sys.argv) == 1:
        font = random.choice(fonts)
        figlet.setFont(font=font)

    elif len(sys.argv) == 3:
        option, font = sys.argv[1], sys.argv[2]
        if option not in ("-f", "--font") or font not in fonts:
            sys.exit("Invalid usage")
        figlet.setFont(font=font)

    else:
        sys.exit("Invalid usage")

    text = input("Input: ")

    print(figlet.renderText(text))

if __name__ == "__main__":
    main()
