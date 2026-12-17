# Homework: Dictionaries

# Objective
Students will create a trivia game given a dictionary of questions and answers. They will ask users a random question and check if their response is correct.

# Learning Outcomes
This homework will help students get familiar with iterating over dictionaries and using built-in methods to view and edit different parts of the dictionary.  

For this homework you need to complete four tasks:

  1. Fill out the `rand_question` function.
  2. Fill out the `get_answer` function.
  3. Fill out the `check_answer` function.
  4. Fill out the `main` function. 

An example print out looks like this:
```
What is the largest mammal?Blue Whale
Correct!
You have 10 points!
Would you like to play again? (y/n) y
Where were the 2000s Olympics held?mexico
Incorrect!
You still have 10 points.
Would you like to play again?n
Thank you for playing! Your final score is 10 points. 
```

## Task 1: rand_question

Select a random key from the given dictionary and return the chosen question.

  * In the rand_question function, remove `return` and write your code there. 
  * Create a list of dictionary keys (hint: There is a built in method for viewing keys) and save this in the variable `question_list` 
  * Select a random question from the list using random.choice(), and save in the variable `chosen_question`
  * Return `chosen_question`

## Task 2: get_answer

Collect the user's answer to the randomly chosen question.

  * Delete `return` and instead write your code. 
  * Use the input function to get the user's response to the `chosen_question`. The response should be made all lowercase. Save this in the        variable `user_answer`.
  * Return `user_answer`

## Task 3: check_answer

Check if the user's answer is the same as the question's corresponding dictionary value. 

  * Delete `return` and instead write your code.
  * Construct a for loop that goes through each key and value pair in trivia_dict. 
  * For each key, check if the key is the same as the `chosen_question`. If it is not, continue going through the loop.
  * If the key is the `chosen_question`, check if the corresponding dictionary value is the same as `user_answer`. If it is not print "Incorrect" and "You still have < points > points." in separate print statements. 
  * If the `user_answer` is the same as the dictionary value, add 10 to the variable `points`. Print "Correct!" and "You have < points > points!" in separate print statements.   
  
## Task 4: main

Construct a main that continues calling each function in order, with the appropriate arguments, until the user chooses to stop playing. 

 * Delete `pass` and write your code inside the given while loop.
 * Call the `rand_question` function and save the output in a variable.
 * Call the `get_answer` function, using the output of `rand_question` as an argument. Save the output in a new variable.
 * Call the `check_answer` function. The arguments should be the output of `rand_question` and `get_answer`, respectively.
 * To ensure that the same question is not asked twice, remove the randomly selected question from the dictionary (Note: Items can be removed from a dictionary using different built-in methods such as pop()).
 * Next, check if the dictionary is empty. If it is, print "You have answered all of the questions!" and stop the loop. 
 * If the dictionary is not empty, use the `input` function to ask participants if they would like to play again (specify the response options you are looking for).
 * If the user wants to keep playing then continue the loop, if they want to stop playing then stop the loop.
 * After the user is done playing, print "Thank you for playing!" and "Your final score is < points > points." on the same line.

# Class activity: Files

# Learning Goals
This activity aims to address some common mistakes regarding appending and writing to files. After this activity students will be able to determine whether append or write mode is more appropriate for a given scenario. 

# Mistakes and Misconceptions
Students commonly believe that, when a file is opened in append mode, anything written is added to a new line in the file. It is important for students to understand that the text is added after the last character in the file. Additionally, students may get confused about whether they should use write or append mode, since they can both be used to write to a file. This activity emphasizes that anything written in append mode is added on to the original file contents while the text written in write mode replaces the original contents. Another mistake that this activity addresses is trying to read the contents of a file while in write/append mode. In order to get the correct answers, students will need to recognize these common mistakes in the given answer choices.

## Materials
This activity requires two materials:
* A worksheet for the students to fill out
* An instructor guide that provides the structure of the activity, an answer key, and explanations for why each question is right/wrong.

The materials for this activity can be found in this github repository under the names `Sophiab_file_activity` and `Sophiab_instructor_guide`.
