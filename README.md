
# Secure Password Generator and Strength Analyzer

## Project Overview

A Python-based desktop application that generates secure and customizable passwords using cryptographically secure random number generation. It also evaluates password strength using rule-based analysis.

## Features

- Generate passwords from 8 to 64 characters.
- Customizable uppercase and lowercase letters.
- Support for numbers and special characters.
- Password strength analysis (Weak, Medium, Strong).
- Color-coded strength indicator.
- Copy password to clipboard.
- Dark and Light mode.
- Input validation and warning messages.
- User-friendly graphical interface.
- Works offline.



## Application Screenshots

### Dark Mode

![Dark Mode](dark-mode.png.png)

### Light Mode

![Light Mode](light-mode.png.png)




## Technologies Used

- Python
- Tkinter - Graphical User Interface
- Secrets - Secure random password generation
- String - Character sets
- Regular Expressions (re) - Password strength analysis

## Project Structure

    Secure-Password-Generator/
    |-- main.py
    |-- gui.py
    |-- README.md

## How to Run

Make sure Python 3 is installed on your system.

For the graphical interface:

    python gui.py

For the command-line version:

    python main.py

No external Python packages are required.
Tkinter must be available in your Python installation.

## Security

The application uses Python's secrets module instead of the standard random module for secure password generation.

The password strength analyzer uses basic rules and does not guarantee resistance to all password attacks.

## Future Enhancements

- Password entropy calculation.
- Automatic clipboard clearing.
- Advanced password strength analysis.

## Author

Bhoomika Sahu

B.Tech - Artificial Intelligence and Machine Learning
