"""A tiny example module, used by 07_writing_your_own_module.py."""


def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


def word_count(text):
    return len(text.split())


if __name__ == "__main__":       # runs only when this file is run directly, not when imported
    print(shout("text_tools was run directly"))
