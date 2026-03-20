### This repo have no any value, it was created on request as part of job application.
### License: 0BSD
### Author: Alex Merkulov (c) 2026

# Package Sorter

A robotic arm dispatch function that sorts packages into the correct stack based on their volume and mass.

## Rules

### Rules

Sort the packages using the following criteria:

- A package is **bulky** if its volume (Width x Height x Length) is greater than or equal to 1,000,000 cm³ or when one of its dimensions is greater or equal to 150 cm.
- A package is **heavy** when its mass is greater or equal to 20 kg.

You must dispatch the packages in the following stacks:

- **STANDARD**: standard packages (those that are not bulky or heavy) can be handled normally.
- **SPECIAL**: packages that are either heavy or bulky can't be handled automatically.
- **REJECTED**: packages that are **both** heavy and bulky are rejected.

| Condition          | Stack        |
|--------------------|--------------|
| Neither            | `STANDARD`   |
| Bulky or Heavy     | `SPECIAL`    |
| Bulky **and** Heavy| `REJECTED`   |

## Setup

```bash
cd /usr/src/
git clone https://github.com/arheops/smartetest.git
cd smartetest
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
#.venv\Scripts\activate      # Windows
pip install -r requirements.txt # or just install pytest
```

## Usage

```python
from sort import sort

sort(10, 10, 10, 5)      # "STANDARD"
sort(150, 1, 1, 1)       # "SPECIAL"
sort(200, 200, 200, 25)  # "REJECTED"
```

## Tests

```bash
pytest test_sort.py -v
```
