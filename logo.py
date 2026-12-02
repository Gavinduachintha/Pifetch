from config import RESET

RASPBERRY_RED = "\033[38;2;197;29;74m"
RASPBERRY_GREEN = "\033[38;2;106;193;70m"


LOGO = [
    "          ...::::            ::::...           ",
    "    ...::.;;+;;:;:...       .::;:;;+;:.:..     ",
    "    ..++++++++++++++++.  .+++++++++++++++;..   ",
    "    ..++++++++;.:+++++:. ++++++:.++++++++..    ",
    "      .:++++++++++;..... .:..+++++++++++:..    ",
    "        ..:+++++++:.       ..++++++++....      ",
    "          ....::...:xXXXXXX+...::....          ",
    "          ....::...:xXXXXXX+...::....          ",
    "        .+XXXX+...XXXXXXXXXXX;..+XXXX+.        ",
    "      .;XXX+....::....:::....:::...+XXX;.      ",
    "      ......xXXXXXXXXX   xXXXXXXXXX+.....      ",
    "   .:xXX: xXXXXXXXXXXX;. XXXXXXXXXXXX..XXX;.   ",
    "   .XXXX:.XXXXXXXXXXXX:. XXXXXXXXXXXX..XXXX;   ",
    "   xXXXx: ;XXXXXXXXXX+   .;XXXXXXXXXx..+XXXx   ",
    "  ..xXX.. ...:+x++..;xXXXXx;..:;+:... ..+Xx.   ",
    "  ..xXX.. ...:+x++..;xXXXXx;..:;+:... ..+Xx.   ",
    "    ...+XXX+..   .XXXXXXXXXXX+.. .:XXXXX+..    ",
    "      ;XXXXXXX;..:XXXXXXXXXXXx:.:XXXXXXXX      ",
    "      .;XXXXXXXX:.;XXXXXXXXXx..XXXXXXXXX:      ",
    "        ..XXXXXX:. ......... ..XXXXXX:...      ",
    "                 .XXXXXXXXXXX+..               ",
    "                 ..;xXXXXXX+:.                 ",
]


def get_logo():
    width = max(map(len, LOGO))
    return [
        f"{RASPBERRY_GREEN if index < 5 else RASPBERRY_RED}{line.ljust(width)}{RESET}"
        for index, line in enumerate(LOGO)
    ]
