COMMANDS = {
    "comma": ",",
    "period": ".",
    "question mark": "?",
    "exclamation mark": "!",
    "new line": "\n"
}


def parse_command(text):

    if text in COMMANDS:
        return COMMANDS[text]

    return text