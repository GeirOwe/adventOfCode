# Day 1: Processing IDs

The [part 1 script](day1_2026.py) multiplies the three most common IDs.
The [part 2 script](day1_part2_2026.py) multiplies the three least common.

## Reading the input

Both scripts read one ID per line from `day1_2026_puzzle_input.txt`.
`Path(__file__).with_name(...)` finds the input next to the script, and
`splitlines()` turns its contents into a list of strings:

```python
["57", "57", "55", "57", ...]
```

The scripts currently use the puzzle input. To use the example instead,
change the active `input_path` line to use
`day1_2026_test_puzzle_input.txt`.

## Counting IDs

Both parts use `Counter` to count how often each ID occurs:

```python
counts = Counter(theData)
```

For the example input, the counts are:

```python
{'57': 6, '55': 1, '76': 4, '78': 3, '45': 2, '43': 5}
```

For example, `'55': 1` means that ID `55` appears once. The ID is still
a string because it was read from a text file.

## Part 1: Three most common IDs

The processing function is:

```python
return prod(int(id) for id, count in Counter(theData).most_common(3))
```

Working from the inside out:

1. `Counter(theData)` counts each ID.
2. `.most_common(3)` returns the three IDs with the highest counts, together
   with those counts. For the example, this is:

   ```python
   [('57', 6), ('43', 5), ('76', 4)]
   ```

3. `for id, count in ...` takes each pair apart. For the first pair, `id`
   is `'57'` and `count` is `6`. The count was needed to select the IDs,
   but it is the **ID**, not the count, that gets multiplied.
4. `int(id)` converts each selected ID from text to a number.
5. `prod(...)` multiplies those numbers and returns the result:

   ```text
   57 * 43 * 76 = 186276
   ```

The one-line calculation is equivalent to:

```python
counts = Counter(theData)
most_common = counts.most_common(3)

result = 1
for id, count in most_common:
    result = result * int(id)
return result
```

## Part 2: Three least common IDs

The processing function is:

```python
counts = Counter(theData)
least_common = sorted(counts, key=lambda id: counts[id])[:3]
return prod(int(id) for id in least_common)
```

1. `Counter(theData)` produces the same counts as in part 1.
2. `sorted(counts, key=lambda id: counts[id])` sorts the **IDs** by their
   counts, from smallest to largest. `lambda id: counts[id]` tells `sorted`
   which count to use for each ID. For the example, the result is:

   ```python
   ['55', '45', '78', '76', '43', '57']
   ```

3. `[:3]` keeps the first three IDs: `['55', '45', '78']`.
4. `int(id)` converts each selected ID to a number, and `prod` multiplies
   them:

   ```text
   55 * 45 * 78 = 193050
   ```

In both parts, IDs with equal counts are selected in the order they first
appeared. If there are fewer than three distinct IDs, the available IDs are
multiplied; an empty input produces `1`.

## Running and testing

From the repository root in PowerShell:

```powershell
py .\2026\day1_2026.py
py .\2026\day1_part2_2026.py
py -m unittest discover -s 2026
```

You can also open either script in VS Code and press **F5**.
