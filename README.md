# adventOfCode
the advent of code challenge.
found at url: https://adventofcode.com

Puzzle scripts and their inputs are organized into year folders. To run an
older script, first change into its year folder so it can find its input:

```powershell
cd 2022
py .\day22022.py
```

In VS Code, open the desired Python file and press F5. The debugger runs it
from its own folder. Shared templates, snippets, and their input files are
in the `snippets` folder; run them from that folder as well.

Run the 2026 tests from the repository root with:

```powershell
py -m unittest discover -s 2026
```
