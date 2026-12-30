# 06 · PEP 257: docstrings

**The practice.**
- Every public module, class, and function gets a docstring in `"""triple double quotes"""`.
- The first line is a one-line summary that ends with a period. A short docstring stays on one line.
- For functions, phrase the summary as a command ("Return ...", not "Returns ...").

**Why.** Docstrings are what `help()`, IDE tooltips, and documentation generators show. They become the documentation people actually read, so they are worth writing well.

**Source.** [PEP 257 – Docstring Conventions](https://peps.python.org/pep-0257/)

## Before → after

```python
def refills_left(rx):
    '''
    refills left
    '''
```

```python
def refills_left(rx):
    """Return how many refills the prescription has left."""
```

## Your exercise

Add a module docstring and function docstrings to `practice.py`, and fix the existing docstring so that it follows PEP 257.
