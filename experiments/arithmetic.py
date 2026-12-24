import re

def evaluate(text, expected):
    if not isinstance(text,str) or type(expected) is not int:
        raise ValueError('text and integer expected')
    text = text.strip()
    match = re.fullmatch(r'([+-]?\d+)',text)
    if match:
        return 'PASS' if int(match[1]) == expected else 'WRONG_VALUE'
    match = re.fullmatch(r'\s*([+-]?\d+)\s*\*\s*([+-]?\d+)\s*=\s*([+-]?\d+)(?:\s+Resultado:\s*([+-]?\d+))?\s*',text)
    if not match:
        return 'UNPARSED'
    a,b,c = map(int,match.groups()[:3])
    final = match[4]
    return 'FORMAT_ONLY' if a*b == c == expected and (final is None or int(final)==c) else 'WRONG_VALUE'
