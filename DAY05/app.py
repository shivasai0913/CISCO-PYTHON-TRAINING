import re

def get_operation(text):
    match = re.search(r'https?://', text)
    if match:
        return match.group().replace('://', '')