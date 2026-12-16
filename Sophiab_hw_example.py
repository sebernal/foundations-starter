import random
trivia_dict = {
    'What is the largest mammal?' : 'blue whale',
    'What is the first name of the main character in the first hunger games movie?' : 'katniss',
    'Where were the 2000s Olympics held?' : 'australia',
    'Who was the first president of the U.S.?' : 'george washington',
    'Which planet in our solar system has the most moons?' : 'saturn',
    'What is the hardest natural substance on earth?' : 'diamond',
    'What species of bird can fly backwards?' : 'hummingbird'}
points = 0

def rand_question():
    '''Use the random module to select a question from the list of keys
    and return the chosen question'''
    question_list = list(trivia_dict.keys())
    chosen_question = random.choice(question_list)
    return chosen_question

def get_answer(chosen_question):
    '''Cast the chosen question into an input function to get the user's answer and
    reuturn user answer'''
    user_answer = input(chosen_question).lower()
    return user_answer

def check_answer(chosen_question,user_answer):
    '''Prints whether the user's answer is correct or incorrect'''
    global points
    for question, answer in trivia_dict.items():
        if question == chosen_question:
            if answer == user_answer:
                points += 10
                print("Correct!")
                print(f"You have {points} points!")
            else:
                print("Incorrect!")
                print(f"You still have {points} points.")
        else:
            continue         
def main():
    '''Continues calling the above function with inputs until dictionary is empty or player wants to stop'''
   #create loop
    while True:
        #ask user a random question 
        x = rand_question()
        #Get answer to question
        y = get_answer(x)
        #Check if answer is correct
        check_answer(x,y)
        #remove the chosen question from dictionary
        trivia_dict.pop(x)
        #Check if the dictionary is empty. If it is, stop the loop. 
        if not trivia_dict:
            print("You have answered all of the questions!")
            break
        #Ask user if they would like to continue playing
        play_again = input("Would you like to play again?(y/n) ")
        #If yes continue the loop
        if play_again == 'y':
            continue
        #If no, stop the loop
        if play_again == 'n':
            break
    print("Thank you for playing!", end="")
    print(f" Your final score is {points} points.")

if __name__=="__main__":
    main()
   

   

