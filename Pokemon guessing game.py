# Micah Donofrio
# 10-16-25
# Fun game that prompts user for data to populate a list and then does fun things with the data
    
    #Create an empty list to store the answers in
    
    #Declare a constant that stores your answer to the question (just 1 answer), and one to store the number of items to be entered (5)
    #Declare and initialize a variable for play again
    
    #Display a friendly attractive Title
    #Display a short intro to the game and any rules they should know
       
    #For every time the user said yes they do want to play again do the following:
    
   
        #Ask the user a question 5 times and add their answer from each time to a list
    
            
        #Display your answer to the question - using the constant in the output
           
        #If your answer is also in the list display something like "I see we might know the same person as you wrote 'Your Answer' also!" (or whatever your question was about if not a name)
        #Otherwise display something like "I see that you don't have a favorite person named 'Your Answer', let's add that name to our list" - and Add the name to the end of the list (or whatever your question was about if not a name)
           
        #Display "Now let's do some fun things with our list of (whatever the list is of):"
        #Sort the list in ascending order using the sort method
        #Display "Here is the list in alphabetical order 'list' "
           
        #Display "The last item in the list now is 'display last item in list' " using -1
           
        #Display "I can count how many items are in the list. There are 'num items in list'  items in the list" (using len)
           
        #Use an infinite loop (while True) to ask the user to enter an item to be removed from the list.
        #if the item the user enters is in the list delete it and exit the loop (use break)
        #if the item is not in the list display "Sorry, that item is not in the list, please try again" and keep asking for an item in the list
           
        #Display the number of items in the list now with a friendly sentence
        #Loop through the list and display each item on its own line
       
        #Use 1 additional method we learned (not already used) or slicing to display something fun to the user
     
        #Prompt user if they want to play again
           
    #Display a simple outro

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




import sys 

# --- Constants and Initialization ---
userPokemonList = [] # The list for their favorites. Using snake_case for the list name now.
print(">>> GUESSING MY FAVORITE POKEMON, NEW ROUND STARTED <<<")

MY_POKEMON = "GANGAR" # The constant the user needs to guess! Is Gengar, the best ghost type (in my opinion)!
NUM_STAGES = 5 # Number of items the user MUST enter for their favorite list.

def main():
    # This is the main function where EVERYTHING HAPPENS.
    # It controls the whole game loop for the user input part of the program.
    
    # initialize loop variable. Using 'Y' for yes to keep things simple.
    Do_We_Play_Again = 'Y' 

    # --- Display Title and Intro ---

    print("===================================================")
    print("        THE ULTIMATE POKEMON GUESSING GAME")
    print("===================================================")
    print("\nHey! Welcome to my Pokemon Gussing Game! We're gonna see if")
    print("you can guess my favorite Pokémon! ")
    print(f"You'll have {NUM_STAGES} chances to guess what my favorite Pokémon by naming your favorites.")
    print("and we'll see if it happens to be *my* favorite! (It's a Ghost-type!)")
    print("Please type you answers in all CAPS")
    print("Enter 'GIVEUP' at any time to see the answer!")
    print("\n-------------------------------------------------------------------------------------\n")

    # --- Main Game Loop ---
    while Do_We_Play_Again.upper() == 'Y':
        userPokemonList.clear()
        
        game_is_over = False 
        
        
        for i in range(NUM_STAGES):
            if game_is_over:
                break
            
            user_input_pokemon = input(f"Guess #{i+1}: What do you think is my favorite Pokémon? (or 'GIVEUP'): ").strip().upper()
            
            if user_input_pokemon == 'GIVEUP':
                print(f"\nAh, you gave up! My ultimate favorite Pokémon is: **{MY_POKEMON}**! 👻")
                game_is_over = True
                continue

            if user_input_pokemon == MY_POKEMON:
                print(f"!!! You guessed {MY_POKEMON}! That's my favorite Pokemon! Great job. !!!")
                game_is_over = True
            
            userPokemonList.append(user_input_pokemon)


    print("\n----------------------- POST-GAME ANALYSIS -----------------------")

    if MY_POKEMON not in userPokemonList:
        userPokemonList.append(MY_POKEMON)
            
        print("-------------------------------------------------------------------\n")
        
        # --- List Manipulation Section ---
    
        print("\nNow let's do something fun with our list of Pokemon:")
        
        userPokemonList.sort()
        
        print("Here's Your List in Alphabetical Order:")
        print(userPokemonList)

        last_item = userPokemonList[-1]
        print(f"The Pokémon that appears last alphabetically is: '{last_item}'. ")
        
        how_many_items = len(userPokemonList)
        print(f"Total number of Pokémon in the list (including mine) is: {how_many_items}")

        print("\nTime to REMOVE the Pokémon you like the LEAST.")
        while True:
            pokemon_to_remove = input("Which Pokémon do you want to REMOVE from the list? ").strip().upper()
            
            if pokemon_to_remove in userPokemonList:
                userPokemonList.remove(pokemon_to_remove)
                print(f"SUCCESS! '{pokemon_to_remove}' has been deleted from your list of favorites.")
                break
            else:
                print(f"ERROR: '{pokemon_to_remove}' is not in the list! Try again (it needs to match exactly).")

        new_count = len(userPokemonList)
        print(f"\nFinal list size check! We are down to {new_count} Pokémon.")
        
        print("Printing the FINAL List of Favorites one by one:")
        for pokemon_name in userPokemonList:
            print(f"--> Pokémon in the List: {pokemon_name}")

        print("-" * 30)

        first_part_of_path = userPokemonList[:3]
        print(f"\nBONUS LIST:")
        if first_part_of_path:
            print(f"The FIRST THREE Pokémon on the list are:")
            print(first_part_of_path)
        else:
            print("List is too short to show the first three items! Too much deleting happened!")


        print("\n" + "~" * 40)
        Do_We_Play_Again = input("Do you want to play the GUESSING GAME again? (Enter Y for Yes, anything else for No): ")
        print("~" * 40)


    print("\nThanks for trying to guess my favorite pokemon by playing this little game! Catch ya later!")




main()


