#!/usr/bin/env python3
"""Brainfuck to C transpiler."""
import sys, re

C_TEMPLATE = """#include <stdio.h>
int main() {{
    unsigned char tape[30000] = {{0}};
    unsigned char *ptr = tape;
{body}
    return 0;
}}
"""

def transpile(code):
    code = re.sub(r'[^><+\-\.\,\[\]]', '', code)
    lines = []; indent = 1
    i = 0
    while i < len(code):
        c = code[i]
        if c in '><+-':
            count = 1
            while i+count < len(code) and code[i+count] == c: count += 1
            pad = '    ' * indent
            if c == '>': lines.append(f'{pad}ptr += {count};')
            elif c == '<': lines.append(f'{pad}ptr -= {count};')
            elif c == '+': lines.append(f'{pad}*ptr += {count};')
            elif c == '-': lines.append(f'{pad}*ptr -= {count};')
            i += count
        elif c == '.': lines.append('    '*indent + 'putchar(*ptr);'); i += 1
        elif c == ',': lines.append('    '*indent + '*ptr = getchar();'); i += 1
        elif c == '[': lines.append('    '*indent + 'while (*ptr) {'); indent += 1; i += 1
        elif c == ']': indent -= 1; lines.append('    '*indent + '}'); i += 1
        else: i += 1
    return C_TEMPLATE.format(body='\n'.join(lines))

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: bf_to_c.py <file.bf|code> [-o output.c]"); sys.exit(1)
    try: code = open(sys.argv[1]).read()
    except: code = sys.argv[1]
    c_code = transpile(code)
    if '-o' in sys.argv:
        out = sys.argv[sys.argv.index('-o')+1]
        open(out, 'w').write(c_code)
        print(f"Wrote {out}")
    else:
        print(c_code)
