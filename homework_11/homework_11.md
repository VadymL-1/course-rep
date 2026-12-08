# Homework 11: ABC

A Python script that models alphabets with classes and inheritance.

## Class structure

### `Alphabet`

The base class, described by:

- `lang`: the language
- `letters`: a list of letters

Methods:

- `print()`: prints all the letters of the alphabet
- `letters_num()`: returns the number of letters

### `EngAlphabet(Alphabet)`

Inherits from `Alphabet` and represents the English alphabet.

- `__init__()` calls the parent `__init__()` with the language code `"En"` and the string `"ABCDEFGHIJKLMNOPQRSTUVWXYZ"`
- `_letters_num`: a static (class-level) attribute storing the number of letters (26)

Methods:

- `is_en_letter(letter)`: returns `True` if the letter belongs to the English alphabet, otherwise `False`
- `letters_num()`: overridden to return the `_letters_num` attribute
- `example()`: a static method that returns an example text in English

## Tests

The `main` block:

1. Creates an `EngAlphabet` object
2. Prints the alphabet letters
3. Prints the number of letters
4. Checks whether `'F'` belongs to the English alphabet
5. Checks whether `'Щ'` belongs to the English alphabet
6. Prints an example text in English

## How to run

```bash
python homework_11.py
```

## Result

```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Number of letters: 26
Is 'F' an English letter? True
Is 'Щ' an English letter? False
Example text: London is the capital of Great Britain.
```

![Result](homework_11_result.png)

## Files

- `homework_11.py`: the script
- `homework_11_result.png`: screenshot of the output
- `homework_11.md`: this description
