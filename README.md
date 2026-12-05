# Signatures

## Brainfuck

geeky signature (138 bytes; 5.3 instructions per character)

```bf
>----[[------<+>>---
->>----<<<]->]<<<<<-
--.---.<-.<<<++.<++.
>+++.<.<++++.>>>>.--
-.+.----.<.>>>.>-.--
---.>+.<--.<<-.>.<<.
<<.<<.>--.>+++.--.
```


![signature](brainfuck/bf-signature-138.png)

### How it works

The program needs 8-bit cells that wrap around (`0 - 1 = 255`).

Create the following values at the first places of memory ```42, 99, 103, 115, 111, 111, 103, 111, 63```

```bf
>----[[------<+>>---->>----<<<]->]
```

The inner loop `[------<+>>---->>----<<<]` works on the current cell `c`. On each pass it does `c -= 6`, `(c-1) += 1`, `(c+1) -= 4` and `(c+3) -= 4`, until `c` wraps to 0. Then `->` sets `c` to 255 and moves right: if the new cell is not 0, the outer `]` runs the same code on it. So the setup is a cascade over cells 1 to 10:

* the `-4` steps pre-load the cells that come next, which sets how many passes each of them takes (42, 100, 104, 116, 112, 112, 104, 112, 64 and 16);
* each pass adds 1 to the previous cell, which holds 255, so after `n` passes it ends at `n - 1` (cell 0, which starts from 0, ends at 42);
* the cascade stops at cell 11, where the `-4` steps add up to `-512`, which is 0.

The values created, and the letters printed from each cell:

| Cell | Value | Notes |
|------|-------|-------|
| 0    |  42   | `*` — prints `.` `.` |
| 1    |  99   | `c` — prints `e` `e` `c` |
| 2    | 103   | `g` — prints `i` `l` `l` `o` `m` |
| 3    | 115   | `s` — prints `s` |
| 4    | 111   | `o` — prints `o` `l` `m` `i` `i` |
| 5    | 111   | `o` — prints `n` `m` |
| 6    | 103   | `g` — prints `d` `a` `a` `a` |
| 7    | 111   | `o` — prints `n` `i` `g` |
| 8    |  63   | `?` — prints `@` |
| 9–13 | 15, 255, 0, 0, 192 | unused leftovers (the pointer is left on cell 11) |

Then dump each letter by navigating between cells and adjusting values with `+`/`-`:

```
 d   a  n   i   e   l   e   .  o   l   m   i   s   a  n   i   @  g   m   a  i   l   .  c  o   m 
100 97 110 105 101 108 101 46 111 108 109 105 115 97 110 105 64 103 109 97 105 108 46 99 111 109 
```

Compared with the previous 148-byte solution, the setup shrinks from 48 to 34 bytes while the output code grows from 100 to 104 bytes, for a net gain of 10 bytes.

The program was found by a computer search rather than by hand: setup loops of this kind are enumerated and, for each one, the shortest output code is computed exactly with dynamic programming. Its optimality is not proven.

### Tools

* https://copy.sh/brainfuck/
* https://ashupk.github.io/Brainfuck/brainfuck-visualizer-master/
* https://tnu.me/brainfuck/generator

## Design

![signature](design/mad4j-logo.png)

## C64 Quine

```
1 READA$:PRINTA$CHR$
(34)A$CHR%(34):DATA"
1 READA$:PRINTA$CHR$
(34)A$CHR%(34):DATA"
```

![signature](c64quine/c64quine-signature.png)

## Numbers

### Hex

```
Daniele Olmisani
44616E69656C65204F6C6D6973616E69

daniele.olmisani@gmail.com
64616E69656C652E6F6C6D6973616E6940676D61696C2E636F6D

01100100 01100001 01101110 
01101001 01100101 01101100 
01100101 00101110 01101111 
01101100 01101101 01101001 
01110011 01100001 01101110 
01101001 01000000 01100111 
01101101 01100001 01101001 
01101100 00101110 01100011 
01101111 01101101

```

### Mobile

```python
print((int.from_bytes(hashlib.sha256(b"=SHAT").digest())+63) % 10**10)
```

```latex
\[|SHA_{256}(=SHAT)+63|_{10^{10}}\]
```

![mobile](mobile.png)

Otherwise...

Python:

```python
print(map(ord,'舩숹'))

# whithout spaces
# print(*map(ord,'舩숹'),sep='')
```

J (APL):

```j
,/":u:'舩숹'
```

### Some useful tips

``` bash
$ echo -n "Daniele Olmisani" | hexdump -v -e '/1 "%02X"' ; echo
44616E69656C65204F6C6D6973616E69
```
