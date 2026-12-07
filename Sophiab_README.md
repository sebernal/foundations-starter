# Homework: Dictionaries

# Objective
Students will create a trivia game given a dictionary of questions and answers. They will ask user's to 
answer a random question and check if their response is correct.

# Learning Outcomes
This homework will help students get familiar with iterating over dictionaries and using built-in methods to view different parts of the dictionary.  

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

This function selects a random key from the given dictionary and returns the chosen question.

  * In the rand_question function, remove `return` and write your code there. 
  * Create a list of dictionary keys (hint: There is a built in method for viewing keys) and save this in the variable `question_list` 
  * Select a random question from the list using random.choice(), and save in the variable `chosen_question`
  * Return `chosen_question`

## Task 2: get_answer

This function collects the user's answer to the randomly chosen question.

  * Delete `Return` and instead write your code. 
  * Use the input function to get the user's response to the `chosen_question`. Save this in the variable `user_answer`
  * Return `user_answer`

## Task 3: check_answer

Check if the user's answer the same as the question's corresponding dictionary value. 

  * Delete `Return` and instead write your code.
  * Construct a for loop that goes through each key and value pair in trivia_dict. 
  * For each key, check if the key is the same as the `chosen_question`. If it is not, continue going through the loop.
  * If the key is the `chosen_question`, check if the corresponding dictionary value is the same as `user_answer`. If it is not print "Incorrect" and "You still have <points> points." in separate print statements. 
  * If the `user_answer` is the same as the dictionary value, add 10 to the variable `points`. Print "Correct!" and "You have <points> points!" in separate print statements.   
  
## Task 4: main

Construct a main that continues calling each function in order, with the appropriate arguments, until the user chooses to stop playing. 

 * Delete `pass` and write your code inside the given while loop.
 * Call the `rand_question` function and save the output in a variable.
 * Call the `get_answer` function, using the output of `rand_question` as an argument. Save the output in a new variable/
 * Call the `check_answer` function. The arguments should be the output of `rand_question` and `get_answer`, respectively.
 * Use the input function to ask participants if they would like to play again (specify the response options you are looking for). If the user wants to keep playing then continue the loop, if they want to stop playing then stop the loop.
 * After the user is done playing, print "Thank you for playing!" and "Your final score is <points> points"

# Class activity: Files

# Learning Goals
This activity aims to address some common mistakes regarding appending and writing to files. 

# Mistakes and Misconceptions
When a file is opened in append mode, anything that is written is added on to the end of the file. It is important for students to understand that the text is added on to the last line of the file rather than a new line. Students may get confused about whether they should use write or append mode, since they can both be used to write to a file. This activity emphasizes that anything written in append mode is added on to the original file contents while the text written in write mode replaces the original contents. Another mistake that this activity addresses is trying to read the contents of a file while in write/append mode. In order to get the correct answers, students will need to recognize these common mistakes in the given answer choices. 

## Students Responses
Question 1
 * Option 1: The student was able to correctly identify the code that results in the given printout. Since text was being added onto the original file contents the file should be opened in append mode. In append mode, the text is added directly after the last character so \n must be used to add the text to a new line.
 * Option 2: The student chose write mode instead of append mode. This code will erase the original text and only print the new content. If students pick this option, it suggests that they are struggling to distinguish between the purpose of append and write mode. The instructor should clarify the difference between the two modes, if this option is picked.
 * Option 3: The student was able to correctly identify the mode that the file should be opened in. However, they did not include \n to write the text on a different line. If this option is picked, the instructor should remind the students that, in append mode, the text is added wherever the cursor leaves off which is often directly after the last character.

 Question 2
  * Option 1: The student correctly recognized that the file should be opened in write mode, in order to replace the existing text. They also knew what text to write to the file. However, they did not catch that the file could not be read because the file was opened in write mode. Students who chose this response should be reminded that write/append mode only allows you to write to a file and it must be opened in a different mode to read it ('r', 'w+', 'a+').
  * Option 2: This code uses write mode, however, it attempts to edit the grade in place instead of rewriting the grades. Since "80" is the only thing written to the file, the print out will just be "80". Students should be reminded that anything written in write mode replaces the previous file contents, write mode can not be used to edit a specific part of a file.
  * Option 3: The student was able to correctly identify the code that results in the given printout. Since Jack's previous grade had to be replaced with a new one, the file needed to be opened in write mode. Write mode deletes the previous contents so everyones' grade needed to be written to the file. Unlike the first response option, this code closes the file after writing to it and opens it in read mode so that the contents could be read and printed.

## Material List
  * Paper worksheet

## Instructor Guide
  * The instructor should begin by handing out the worksheet to the class. Students should be given 10 minutes to work through the problems.
  * After the students complete the problems, allow time for discussion (~2 minutes) about what they think the answers are.
  * Finally, go through each of the answer options. The instructor should explain why each answer is either right/wrong (see student response section above) and correct any common mistakes that are found in the answers.  

