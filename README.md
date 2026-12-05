# Signatures

## Brainfuck

geeky signature (128 bytes; 4.9 instructions per character)

```bf
+[>---->>++++>>+<<[<
]<<+]<<<.---.<<--.>>
>>++.<++.>+++.<.<<<<
--.>+.---.+.----.>-.
>.<-----.<.<<.>>--.>
-.>.<<++.+++.<.>>>++
.<++.<+.
```


![signature](brainfuck/bf-signature-128.png)

### How it works

The program needs 8-bit cells that wrap around (`0 - 1 = 255`).

Create the following values at the first places of memory ```64, 64, 48, 112, 116, 100, 99, 103```

```bf
+[>---->>++++>>+<<[<]<<+]
```

The loop body starts on a cell `h` (cell 0 at first). On each pass it does `(h+1) -= 4`, `(h+3) += 4` and `(h+5) += 1`, then `[<]` moves left until it finds a 0 cell. Cell `h+2` is always 0, so the pointer normally stops there and `<<+` goes back to `h` and adds 1 to it: the next pass starts on the same cell. But when `(h+3)` has just wrapped to 0, `[<]` does not move, `<<+` lands on `h+1` instead and the next pass starts one cell to the right. So the setup is a cascade of stages, one for each cell from 0 to 8:

* a stage ends when `(h+3)` wraps to 0, that is after `(256 - v) / 4` passes, where `v` is the value it holds when the stage starts. Each pass of the stage two cells before added 1 to it, so `v` is the number of passes of that stage, and cells 0 to 7 take 64, 64, 48, 48, 52, 52, 51 and 51 passes (the first two start from `v = 0`);
* every cell collects `+1` per pass of its own stage, `-4` per pass of the previous stage, `+4` per pass of the stage three cells before and `+1` per pass of the stage five cells before: cell 3, for instance, ends at `48 - 4 * 48 + 4 * 64 = 112`;
* on cell 8, `v = 51` is not a multiple of 4, so `(h+3)` never wraps: the loop ends after 203 passes, when cell 8 itself wraps to 0.

The values created, and the letters printed from each cell:

| Cell | Value | Notes |
|------|-------|-------|
| 0    |  64   | `@` — unused |
| 1    |  64   | `@` — prints `@` |
| 2    |  48   | `0` — prints `.` `.` |
| 3    | 112   | `p` — prints `n` `o` `l` `m` `i` `i` `g` `i` `l` `m` |
| 4    | 116   | `t` — prints `s` `n` `m` `o` |
| 5    | 100   | `d` — prints `d` `a` `a` `a` `c` |
| 6    |  99   | `c` — prints `e` `e` |
| 7    | 103   | `g` — prints `i` `l` |
| 8–13 | 0, 212, 0, 95, 51, 203 | unused leftovers (the pointer is left on cell 8) |

Then dump each letter by navigating between cells and adjusting values with `+`/`-`:

```
 d   a  n   i   e   l   e   .  o   l   m   i   s   a  n   i   @  g   m   a  i   l   .  c  o   m 
100 97 110 105 101 108 101 46 111 108 109 105 115 97 110 105 64 103 109 97 105 108 46 99 111 109 
```

Compared with the previous 138-byte solution, the setup shrinks from 34 to 25 bytes while the output code goes from 104 to 103 bytes, for a net gain of 10 bytes.

The program was found by a computer search rather than by hand: candidate setup loops are mutated and selected by simulated annealing and, for each one, the shortest output code is computed exactly with dynamic programming. Its optimality is not proven.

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
