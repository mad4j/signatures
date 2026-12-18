#!/usr/bin/env python3
"""Builds signature.prg (C64, 49 bytes) and checks it with a tiny BASIC/6502 model.

The model covers LOAD (which relinks the BASIC lines), RUN, SYS, the 6502
subset used and STROUT. It is not a C64 emulator.

Run: python3 build.py
"""
import os

TEXT = "daniele.olmisani@gmail.com"
LOAD = 0x0801
STROUT = 0xAB1E  # BASIC ROM: print the 0-terminated string at A (low) / Y (high)

NEXT = LOAD + 10  # the BASIC line is 10 bytes long: where LOAD's relink points the link
CODE = LOAD + 12  # machine code, after the line and the end-of-program word
STR = CODE + 7  # the string follows the 7 bytes of code

LISTING = [
    ([NEXT & 0xFF, NEXT >> 8],
                         f"{LOAD:04X}  .word ${NEXT:04X}   ; link to the next line, as LOAD's relink writes it"),
    ([0x0A, 0x00],       "0803  .word 10      ; line number"),
    ([0x9E] + [ord(c) for c in str(CODE)],
                         f"0805  SYS {CODE}     ; token $9E + digits"),
    ([0x00],             "080A  .byte 0      ; end of the BASIC line"),
    ([0x00, 0x00],       "080B  .word 0      ; link of the next line: end of program"),
    ([0xA9, STR & 0xFF], f"{CODE:04X}  LDA #${STR & 0xFF:02X}"),
    ([0xA0, STR >> 8],   f"{CODE + 2:04X}  LDY #${STR >> 8:02X}"),
    ([0x4C, STROUT & 0xFF, STROUT >> 8],
                         f"{CODE + 4:04X}  JMP ${STROUT:04X}   ; print and return to BASIC"),
    # PETSCII: $0E selects lower case, then $41-$5A are shown as a-z
    ([0x0E] + [ord(c.upper()) if c.isalpha() else ord(c) for c in TEXT] + [0x00],
                         f"{STR:04X}  string       ; $0E + PETSCII text + 0"),
]


def build():
    body = bytes(b for part, _ in LISTING for b in part)
    return LOAD.to_bytes(2, "little") + body


def load(prg):
    """LOAD: copy the file to $0801, then BASIC relinks the lines ($A533)."""
    mem = bytearray(65536)
    addr = int.from_bytes(prg[:2], "little")
    assert addr == LOAD
    mem[addr:addr + len(prg) - 2] = prg[2:]
    loaded = bytes(mem)

    p = LOAD
    while mem[p + 1] != 0:  # a link with a zero high byte ends the program
        q = p + 4
        while mem[q] != 0:
            q += 1
        q += 1
        mem[p], mem[p + 1] = q & 0xFF, q >> 8
        p = q
    assert bytes(mem) == loaded, "LOAD's relink would change the program"
    return mem


def run(prg):
    """Minimal model of LOAD + RUN + SYS + the 6502 subset used + STROUT."""
    mem = load(prg)

    p = LOAD + 4  # first statement: link and line number are skipped
    assert mem[p] == 0x9E, "not a SYS"
    p += 1
    digits = ""
    while chr(mem[p]).isdigit():
        digits += chr(mem[p])
        p += 1
    assert mem[p] == 0, "SYS must end the line"
    txtptr = p
    pc, a, y = int(digits), 0, 0
    out = bytearray()

    while True:
        op = mem[pc]
        if op == 0xA9:    # LDA #
            a = mem[pc + 1]; pc += 2
        elif op == 0xA0:  # LDY #
            y = mem[pc + 1]; pc += 2
        elif op == 0x4C and mem[pc + 1] | mem[pc + 2] << 8 == STROUT:
            s = a | y << 8
            while mem[s] not in (0x00, 0x22):  # STROUT stops at 0 or "
                out.append(mem[s]); s += 1
            break  # the ROM routine ends with RTS back to BASIC
        else:
            raise AssertionError(f"unexpected opcode {op:02X} at {pc:04X}")

    # back in BASIC: end of line, then the next link must have a zero high byte
    assert mem[txtptr] == 0 and mem[txtptr + 2] == 0, "BASIC would run on"
    return out


def petscii_lower(data):
    text = ""
    for b in data:
        if b == 0x0E:
            continue
        text += chr(b + 32) if 0x41 <= b <= 0x5A else chr(b)
    return text


if __name__ == "__main__":
    prg = build()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "signature.prg")
    with open(path, "wb") as f:
        f.write(prg)
    for _, line in LISTING:
        print(line)
    shown = petscii_lower(run(prg))
    assert shown == TEXT, shown
    print(f"{len(prg)} bytes -> {shown}")
