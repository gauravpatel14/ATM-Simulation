# Python ATM Simulator

A command-line Automated Teller Machine (ATM) simulation app built with object-oriented Python.

## 🌟 Core Features

* **Masked Login**: Uses `getpass` to hide typed PIN inputs.
* **Data Security**: Private attributes protect account PINs and balances.
* **File Storage**: Saves unique `.txt` files for every account log.
* **Input Checking**: Blocks negative numbers and bad PIN entries.

## 🏗️ System Architecture

* **`Account` Class**: Handles balances, verifies PINs, writes transaction histories.
* **`ATM` Class**: Runs the main interface loop, authenticates users.

## 🚀 Setup Instructions

### Prerequisites
* Python 3.x installed on your computer.

### Execution
1. Save source code as `atm.py`.
2. Open terminal in file directory.
3. Run command: `python atm.py`.

*Note: Native terminal execution is recommended; some IDE tools don't support hidden `getpass` text fields.*

## 💳 Demo Accounts


| Account Number | PIN Code | Starting Balance |
| :--- | :--- | :--- |
| `ACE79378432` | `4259` | \$1,000.00 |
| `ABC73857295` | `5214` | \$500.00 |

## 📁 File Structure

```text
├── atm.py
├── ACE79378432.txt       # Auto-generated ledger
└── ABC73857295.txt       # Auto-generated ledger
```
