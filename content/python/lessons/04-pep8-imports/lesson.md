# 04 · PEP 8: imports

**The practice.**
- Put imports at the top of the file, one per line (`from x import a, b` is fine).
- Group them: standard library, then third-party, then local, with a blank line between groups.
- Remove unused imports.

**Why.** A reader can see a module's dependencies in one place, sorted groups produce smaller merge conflicts, and an unused import is a small lie about what the code needs.

**Source.** [PEP 8, "Imports"](https://peps.python.org/pep-0008/#imports)

## Before → after

```python
import sys, os
from myapp import models
import json
```

```python
import json
import os
import sys

from myapp import models
```

## Your exercise

Tidy the imports in `practice.py`: one per line, at the top, sorted, and only the ones the code uses.
