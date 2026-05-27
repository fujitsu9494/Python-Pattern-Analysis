# Python Pattern Analysis

A simple Python command-line program that finds the largest product of adjacent digits in a numeric sequence.

## Overview

This project asks the user to enter:

- A sequence of digits
- The number of adjacent digits to analyze

The program then calculates the largest product that can be made from any group of adjacent digits with the selected length.

For example, if the sequence is `1234567` and the adjacent digit length is `2`, the program checks:

```text
1 x 2 = 2
2 x 3 = 6
3 x 4 = 12
4 x 5 = 20
5 x 6 = 30
6 x 7 = 42
```

The largest product is `42`.

## Features

- Accepts user input from the terminal
- Calculates the largest product of adjacent digits
- Includes input validation
- Handles common errors with helpful messages
- Uses a reusable `largest_product()` function

## Project Structure

```text
Python Pattern Analysis/
├── Python Mini Task.py
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.x

No external Python libraries are required.

## Virtual Environment Setup

Create a virtual environment before running the project:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source venv/bin/activate
```

The `venv/` folder is ignored by Git and should not be uploaded to GitHub.

## Environment Variables

This project includes a safe `.env.example` file.

If you need local environment variables, copy `.env.example` to `.env`:

```bash
copy .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

The real `.env` file is ignored by Git to protect private values such as API keys, passwords, and local settings.

## How to Run

1. Open a terminal in the project folder.
2. Run the Python script:

```bash
python "Python Mini Task.py"
```

On some systems, you may need to use:

```bash
python3 "Python Mini Task.py"
```

## Example Usage

```text
Enter a sequence of digits:1234567
Enter the length of adjacent digits:2
the largest product of your input is: 42
```

## Error Handling

The program validates the input and displays an error message when:

- The adjacent digit length is greater than the sequence length
- The adjacent digit length is negative
- The sequence contains non-digit characters

Example:

```text
Enter a sequence of digits:12abc
Enter the length of adjacent digits:2
oops an error occurred: sequence must contain only digit
```

## Function Description

### `largest_product(sequence, length)`

Calculates the largest product of adjacent digits.

**Parameters:**

- `sequence`: A string containing only digits
- `length`: The number of adjacent digits to multiply

**Returns:**

- The largest product found in the sequence

**Raises:**

- `ValueError` if the input is invalid

## Uploading to GitHub

If this folder is not already connected to GitHub, use these commands from inside the project folder:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git
git push -u origin main
```

Replace `YOUR-USERNAME` and `YOUR-REPOSITORY-NAME` with your GitHub username and repository name.

Before pushing, check that `.env` and `venv/` are not staged:

```bash
git status
```

If the repository is already connected, use:

```bash
git add .
git commit -m "Add README"
git push
```
