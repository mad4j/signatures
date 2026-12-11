# Signatures

## Brainfuck

geeky signature (127 characters; 4.9 instructions per character)

```bf
+[>+>>>++++>+>+>----
<[<<]<<---]<+.---.<<
------.>++.<<+.>--.<
.<--.<-.>>>.+.>.>>>.
<<.<<+.>.<<<<<.>>>++
.>-.>>.<.<-.<<.>----
.<<.--.
```


![signature](brainfuck/bf-signature-127.png)

### How it works

The program needs 8-bit cells that wrap around (`0 - 1 = 255`).

Create the following values at the first places of memory ```68, 64, 112, 48, 100, 116, 103, 99, 0, 115```

```bf
+[>+>>>++++>+>+>----<[<<]<<---]
```

The loop body starts on a cell `h` (cell 0 at first). On each pass it does `(h+1) += 1`, `(h+4) += 4`, `(h+5) += 1`, `(h+6) += 1` and `(h+7) -= 4`, then `[<<]` moves left two cells at a time until it finds a 0 cell. Cell `h+2` is 0 when a stage starts, so the pointer normally stops there and `<<---` goes back to `h` and subtracts 3 from it: the next pass starts on the same cell. But when `(h+4)` has just wrapped to 0, `[<<]` stops two cells earlier, `<<---` lands on `h+2` instead (0 becomes 253) and the next pass starts two cells to the right. So the setup is a cascade of stages, one for each even cell from 0 to 8:

* a stage ends when `(h+4)` wraps to 0, that is after `(256 - v) / 4` passes, where `v` is the value it holds when the stage starts. Each pass of the stage two cells before added 1 to it, so `v` is the number of passes of that stage, and cells 0, 2, 4 and 6 take 64, 48, 52 and 51 passes (the first one starts from `v = 0`);
* every stage adds `+1`, `+4`, `+1`, `+1` and `-4` to the cells `h+1`, `h+4`, `h+5`, `h+6` and `h+7` in each of its passes, and `-3` to its own cell `h` in all the passes but the last one (where `<<---` hits `h+2`): cell 5, for instance, ends at `64 + 52 = 116` (stages 0 and 4), cell 9 at `-4 * 48 + 52 + 255 = 115` (stages 2, 4 and 8) and cell 2 at `253 - 3 * 47 = 112`;
* on cell 8, `v = 51` is odd, so `(h+4)` never wraps: the loop ends after 255 passes, when cell 8 itself becomes 0.

The values created, and the letters printed from each cell:

| Cell | Value | Notes |
|------|-------|-------|
| 0    |  68   | `D` — unused |
| 1    |  64   | `@` — prints `@` |
| 2    | 112   | `p` — prints `o` `o` `m` |
| 3    |  48   | `0` — prints `.` `.` |
| 4    | 100   | `d` — prints `e` `e` `g` `c` |
| 5    | 116   | `t` — prints `n` `l` `l` `m` `n` `m` `l` |
| 6    | 103   | `g` — prints `i` `i` `i` `i` |
| 7    |  99   | `c` — prints `d` `a` `a` `a` |
| 8    |   0   | unused (the pointer is left on this cell) |
| 9    | 115   | `s` — prints `s` |
| 10–15 | 0, 99, 47, 51, 255, 4 | unused leftovers |

Then dump each letter by navigating between cells and adjusting values with `+`/`-`:

```
 d   a  n   i   e   l   e   .  o   l   m   i   s   a  n   i   @  g   m   a  i   l   .  c  o   m 
100 97 110 105 101 108 101 46 111 108 109 105 115 97 110 105 64 103 109 97 105 108 46 99 111 109 
```

Compared with the [previous 128-byte solution](brainfuck/bf-signature-128.png), the setup grows from 25 to 31 bytes while the output code goes from 103 to 96 bytes, for a net gain of 1 byte.

The program was found by a computer search rather than by hand: candidate setup loops are mutated and selected by simulated annealing (parallel tempering, with moves that resize, swap, duplicate or split whole runs of identical instructions) and, for each one, the shortest output code is computed exactly with dynamic programming. Exhaustive searches found nothing shorter, both around this setup (up to four single-instruction edits, or three edits of whole runs of instructions) and among all the setups of the same kind (a loop that adds to the cells on its right, a scan loop `[<<]` and a short tail; scan steps of 1, 2 and 3 cells, up to 33 bytes), but its optimality is not proven.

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
