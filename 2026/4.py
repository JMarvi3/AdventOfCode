from current_puzzle import current_puzzle

puzzle = current_puzzle()
input_data = puzzle.input_data

sample_data = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

def test_instructions(i, barcode):
    d = dict()
    for j, c in enumerate(barcode):
        if c == '?': continue
        pos = j % i
        if pos in d and d[pos] != c:
            return False
        d[pos] = c
    return True

def barcode_instructions(barcode):
    symbols = set(barcode) - {'?'}
    if len(symbols) <= 1: return 1
    for i in range(len(symbols), len(barcode)+1):
        if test_instructions(i, barcode):
            return i
    print(f"Error solving: {barcode}")
    raise RuntimeError


answer_a = sum(barcode_instructions(barcode) for barcode in input_data.splitlines())
if answer_a is not None:
    puzzle.answer_a = answer_a
    print('Part1:', puzzle.answer_a)

answer_b = barcode_instructions(input_data.replace('\n', ''))
if answer_b is not None:
    puzzle.answer_b = answer_b
    print('Part2:', puzzle.answer_b)

sample_data = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

# print(barcode_instructions(sample_data.replace('\n', '')))