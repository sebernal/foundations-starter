# Homework: Dictionaries

# Objective
Students will create a trivia game given a dictionary of questions and answers. They will ask user's to 
answer a random question and check if their response is correct. 

For this homework you need to complete four tasks:

  1. Fill out the `rand_question` function.
  2. Fill out the `get_answer` function.
  3. Fill out the `check_answer` function.
  4. Fill out the `main` function. 

An example print out looks like this:
```
What is the last month of the year? December
Correct!
You have 10 points!
Would you like to play again? (y/n) y
Who is the main character of the first hunger games movie?Peeta
Incorrect!
You still have 10 points.
Would you like to play again?n
Thank you for playing!
Your final score is 10 points 
```

## Task 1: rand_question

### define the function

This function selects a random key from the given dictionary and returns the chosen question.

  * In the rand_question function, remove the return line and write your code there. 
  * Create a list of dictionary keys (hint: There is a built in method for viewing keys) and save this in the variable `question_list` 
  * Select a random question from the list using random.choice(), and save in the variable `chosen_question`
  * Return `chosen_question`

## Task 2: get_answer

This function collects the user's answer to the randomly chosen question.

  * Use the input function to get the user's response to the `chosen_question`. Save this in the variable `user_answer`
  * Return `user_answer`

## Task 3: check_answer

Check if the user's answer the same as the question's corresponding dictionary value. 

  * Construct a for loop that goes through each key and value pair in trivia_dict. 
  * For each key, check if the key is the same as the `chosen_question`. If it is not, continue going through the loop. 
  * If the number is a multiple of 5, it should be discarded.
  * Otherwise, you should print the value (as an integer)

### Notes:

This function does not need input parameters and does not return anything.
Also, you do not need to do input checking. If the user inputs a bad input (like a float instead of an int), that's on them. In this homework, just concentrate on the stated objectives.

## Task 4: my_for_loop and my_while_loop functions

These are self-desig functions that take no inputs.

### my_for_loop

The function has to ask for a string from the user. If the string length (use the `len` function) is not in the range [2,5] (between 2 and 5 inclusive), or if the string has spaces, then the function should immediately return.
If the word is of a valid length, then the function should print one of the following things:
  * if the letter is a vowel, it should print: `"letter <let> is a vowel"` (where `<let>` is the letter in question)
  * if the letter is a consonant, it should print: `"letter <let> is a consonant"` (where `<let>` is the letter in question)

### my_while_loop
The function should offer the user three choices, where the user needs to input one of three letters: `a`, `b`, or `c`.
  * if the user selects `a`, the menu should repeat.
  * if the user selects `b`, the function should print `"Goodbye"` and return.
  * if the user selects `c`, the program should exit immediately.
  * if any other letter is selected, the loop should print `"try again"` and the menu should repeat.

# Output Examples


## A: Secret word used, first number greater, "hello", a, d, b

```
Give me a sentence: I love food
You used the secret word!
Give me a first integer: 4
Give me a second integer: 3
First is Greater
Done
3
9
21
27
33
39
Give me a string: hello
h is a consonant
e is a vowel
l is a consonant
l is a consonant
o is a vowel
Choose one option: a, b, or c: a
Choose one option: a, b, or c: d
try again
Choose one option: a, b, or c: b
Goodbye
The End
```

### B: word `dog` used, second number greater, "hello", a, d, b

```
Give me a sentence: my dog is better than yours
You used the word "dog" or the word "Dog"!
Give me a first integer: 2
Give me a second integer: 7
Second is Greater
Done
3
9
21
27
33
39
Give me a string: hello
h is a consonant
e is a vowel
l is a consonant
l is a consonant
o is a vowel
Choose one option: a, b, or c: a
Choose one option: a, b, or c: d
try again
Choose one option: a, b, or c: b
Goodbye
The End
```

### C: word `Dog` used, first number greater, "hello", a, d, b

```
Give me a sentence: Dogma is a so-so movie
You used the word "dog" or the word "Dog"!
Give me a first integer: 7
Give me a second integer: 1
First is Greater
Done
3
9
21
27
33
39
Give me a string: hello
h is a consonant
e is a vowel
l is a consonant
l is a consonant
o is a vowel
Choose one option: a, b, or c: a
Choose one option: a, b, or c: d
try again
Choose one option: a, b, or c: b
Goodbye
The End
```

### D: Try again first, then `Dog`, then numbers equal (twice), Second greater, "hello", a, d, b

```
Give me a sentence: no secret words here
Try again
Give me a sentence: Yak is a Dog with capital D
You used the word "dog" or the word "Dog"!
Give me a first integer: 3
Give me a second integer: 3
Try again
Give me a first integer: 4
Give me a second integer: 4
Try again
Give me a first integer: 5
Give me a second integer: 8
Second is Greater
Done
3
9
21
27
33
39
Give me a string: hello
h is a consonant
e is a vowel
l is a consonant
l is a consonant
o is a vowel
Choose one option: a, b, or c: a
Choose one option: a, b, or c: d
try again
Choose one option: a, b, or c: b
Goodbye
The End
```

### E: word `Dog` used, first number greater, "hi there"

```
Give me a sentence: Dogma is a so-so movie
You used the word "dog" or the word "Dog"!
Give me a first integer: 7
Give me a second integer: 1
First is Greater
Done
3
9
21
27
33
39
Give me a string: hi there
```

### F: word `Dog` used, first number greater, "hello", a, d, c

```
Give me a sentence: Dogma is a so-so movie
You used the word "dog" or the word "Dog"!
Give me a first integer: 7
Give me a second integer: 1
First is Greater
Done
3
9
21
27
33
39
Give me a string: hello
h is a consonant
e is a vowel
l is a consonant
l is a consonant
o is a vowel
Choose one option: a, b, or c: a
Choose one option: a, b, or c: d
try again
Choose one option: a, b, or c: c
```

