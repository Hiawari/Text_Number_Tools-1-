# Text and number tools

A small Python script that asks for a sentence and a whole number, then prints:

- the word count of the sentence
- its longest word
- the sentence reversed
- whether the number is prime

## How to run

Needs Python 3 only, no extra packages.

```
python3 text_number_tools.py
```

## Example

```
Enter a sentence: The quick brown fox, jumps!
Enter a whole number: 97

========================================
TEXT REPORT
========================================
Sentence      : The quick brown fox, jumps!
Word count    : 5
Longest word  : quick
Reversed      : !spmuj ,xof nworb kciuq ehT

========================================
NUMBER REPORT
========================================
Number        : 97
Is it prime?  : Yes
```

## How it is organised

One function per job:

| Function | Job |
|---|---|
| `count_words` | counts the words |
| `longest_word` | finds the longest word (first one if there is a tie) |
| `reverse_sentence` | reverses the sentence, character by character |
| `is_prime` | says whether a number is prime |
| `get_words` | splits a sentence into words without punctuation |
| `read_sentence`, `read_whole_number` | read input and ask again if it is not valid |
| `print_report` | prints the labelled results |

## Notes

- Punctuation is not counted as part of a word, so `fox,` is the word `fox`.
- Numbers below 2 (including negatives) are reported as not prime.
