# Author: Dhia Eddine SOUISSI M2 MIAGE Groupe 2
# Date: 19-12-2025

# Enigma Machine - Python Implementation

Implementation of the Enigma machine in Python (CLI + PyQt6 GUI).

## Requirements

- Python 3.9+ (https://www.python.org/downloads/)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Dhia78/enigma-machine.git
    cd enigma-machine
    ```
2. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Graphical Interface

```bash
python3 enigma_gui.py
```
OR
```bash
python enigma_gui.py
```

### Command-Line Interface

```bash
python3 enigma_cli.py
```
OR
```bash
python enigma_cli.py
```

## Features

- 5 types of historical rotors (I to V)
- 2 types of reflectors (B and C)
- Plugboard with up to 10 pairs
- Configurable rotor positions
- Configurable ring settings
- PyQt6 graphical interface
- Interactive command-line interface

## Detailed User Guide

### CLI - Command-Line Interface

Run the CLI with:
```bash
python3 enigma_cli.py
```
OR
```bash
python enigma_cli.py
```

#### Available commands

| Command  | Description                                   |
|----------|-----------------------------------------------|
| `config` | Set up a new Enigma machine                   |
| `encode` | Encode a message with the current configuration |
| `status` | Show the current machine configuration        |
| `reset`  | Reset the machine configuration               |
| `help`   | Show available commands                       |
| `quit`   | Exit the program                              |

#### Example CLI flow

```
Available rotors: I, II, III, IV, V

Enter 3 rotors (e.g., I II III): I II III
Enter initial positions (A-Z, e.g., A A A): A A A
Select reflector (B/C, default B): B
Enter ring settings (A-Z, e.g., A A A): A A A

Configure plugboard? (y/n): y

Enter a pair (e.g., A Z) or 'done': A Z
A <-> Z added
Enter a pair (e.g., A Z) or 'done': B Y
B <-> Y added
Enter a pair (e.g., A Z) or 'done': done

Enter the message to encode: HELLO

Original message:  HELLO
Encoded message:   ILYDZ

==================================================
CURRENT CONFIGURATION
==================================================
Rotors:      I - II - III
Positions:   A A F
Reflector:   B
Plugboard:   A<->Z, B<->Y
==================================================
```

### GUI - Graphical Interface

Run the GUI with:
```bash
python3 enigma_gui.py
```
OR
```bash
python enigma_gui.py
```

#### Example GUI flow

1. Click **Configuration** from the menu
2. Select rotors: I, II, III
3. Set positions: A, A, A (default)
4. Set ring settings: A, A, A (default)
5. Select reflector: B
6. Add a plugboard pair: A ↔ Z
7. Add another pair: B ↔ Y
8. Click **Save configuration**
9. Click **Encoding interface**
10. Type the message: "HELLO"
11. Click **Encode input**
12. View the encoded message and machine state
13. Type another message to encode (machine state persists)
14. Click **Reset** to restore the machine to its initial state
15. Click **Edit** to modify the configuration

## Architecture

```
enigma-machine/
├── src/                      # Source code
│   ├── __init__.py
│   ├── cli.py                # CLI implementation
│   └── enigma_machine.py     # Main Enigma machine
│   ├── plugboard.py          # Plugboard (max 10 pairs)
│   ├── reflector.py          # Reflector implementation (B, C)
│   ├── rotor.py              # Rotor implementation (5 types)
├── ui/
│   ├── __init__.py
│   └── gui.py                # PyQt6 graphical interface
├── enigma_cli.py             # CLI entry point
├── enigma_gui.py             # GUI entry point
├── requirements.txt          # Dependencies
└── README.md
```