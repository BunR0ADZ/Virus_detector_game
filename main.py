"""

Program: This program is a story-style game called Virus Detector. 
The player is given a limited number of clues and lives and must use the clues to figure out 
which computer virus has infected their fictional system. Each wrong guess costs the player one 
life, and the game ends when they identify the virus or run out of lives. The clues cover both hardware and software symptoms. 
No actual malware is included in the program. 

Author: Cayleb Hurley
Date: December 6th 2026

Game logic. Works for any story in stories.py.
Run with:  python main.py
"""

import random
from stories import STORIES

MAX_HEARTS = 3

# The story data is stored in lists, so we find each piece by its position
# (index). These names just make the numbers easier to read.
#   story  = [title, intro, stages, explanation]
#   stage  = [scenario, choices, hint]
#   choice = [text, feedback]
TITLE = 0
INTRO = 1
STAGES = 2
EXPLANATION = 3

SCENARIO = 0
CHOICES = 1
HINT = 2

TEXT = 0
FEEDBACK = 1


#################### Helper Functions ####################

def get_choice(prompt, valid_options):
    """Keep asking until the player types one of the valid options.
    .strip() removes stray spaces and .lower() lets 'R' and 'r' both work."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid_options:
            return answer
        print(f"Please enter one of: {', '.join(valid_options)}")


def show_hearts(hearts):
    # "<3 " * hearts repeats the string once per heart, e.g. 2 hearts -> "<3 <3 "
    print("Hearts left: " + "<3 " * hearts + f"({hearts})")


#################### Core Logic ####################

def play_stage(stage, hearts):
    """
    Play one stage (the intro uses this too).
    Returns (result, hearts); result is "passed", "menu", or "out" (no hearts left).
    """
    # This loop runs once per attempt. A wrong answer with hearts left
    # sends the player back to the top (when they type R) with a new shuffle.
    while True:
        # The correct choice is always first in the story data, so grab it
        # BEFORE shuffling. We compare against it later to check the answer.
        correct = stage[CHOICES][0]

        # [:] makes a copy of the list. Shuffling the copy means the original
        # data in stories.py keeps the correct answer first for the next attempt.
        choices = stage[CHOICES][:]
        random.shuffle(choices)

        print("\n" + stage[SCENARIO])
        # range(len(choices)) gives 0, 1, 2. We show number + 1 so the player sees 1, 2, 3
        for number in range(len(choices)):
            print(f"  {number + 1}. {choices[number][TEXT]}")

        # The intro has an empty string "" for its hint, so only offer a hint
        # if there is actually one to show
        if stage[HINT] != "":
            if get_choice("Want a hint? (y/n): ", ["y", "n"]) == "y":
                print("Hint:", stage[HINT])

        guess = get_choice("Your choice: ", ["1", "2", "3"])
        # The player types 1-3 but Python lists start at 0, so subtract 1
        picked = choices[int(guess) - 1]
        print("\n" + picked[FEEDBACK])

        # Each choice is a list like [text, feedback]. If the picked list matches the correct one, the answer was right.
        if picked == correct:
            show_hearts(hearts)
            return "passed", hearts

        # Wrong answer: lose a heart
        hearts -= 1
        print("You have lost 1 heart.")
        show_hearts(hearts)

        if hearts <= 0:
            return "out", hearts

        action = get_choice("Type R to try again or M for the menu: ", ["r", "m"])
        if action == "m":
            return "menu", hearts
        # If they typed "r", the while loop goes around again


def play_story(story, allow_replay=True):
    """
    Play one story from intro to end stage.
    Returns the hearts left if the story was finished, or None if the player
    quit to the menu.
    allow_replay is False in story mode, so the "play again?" prompt is skipped.
    """
    # Outer loop: "continue" anywhere inside restarts the whole story from the top
    while True:
        print("\n" + "=" * 40)
        print(story[TITLE])
        print("=" * 40)

        hearts = MAX_HEARTS  # hearts reset every time the story (re)starts
        restart = False

        # Put the intro in a list and add the 3 stages after it, so one
        # loop plays everything in order: intro, stage 1, stage 2, stage 3
        all_stages = [story[INTRO]] + story[STAGES]

        for stage in all_stages: ## Inner Loop ###
            result, hearts = play_stage(stage, hearts)

            if result == "menu":
                return None  # None tells the caller the player quit
            if result == "out":
                print("\nYou're out of hearts!")
                action = get_choice("Type R to restart the level or M for the menu: ", ["r", "m"])
                if action == "m":
                    return None
                restart = True
                break  # leave the for loop early

        # "break" only exits the for loop, so we use this flag to also
        # jump back to the top of the while loop and restart the story
        if restart:
            continue

        # End stage
        print("\n--- Scenario Review ---")
        print(story[EXPLANATION])
        print(f"Hearts left: {hearts}")

        if allow_replay:
            action = get_choice("\nType M for the main menu or P to play again: ", ["m", "p"])
            if action == "p":
                continue  # replay the same story

        return hearts


def calculate_score(hearts):
    """ Your score is calculated by the amount of hearts you have * 100"""
    return hearts * 100


def story_mode():
    """Play every story in one sitting for a combined score."""
    total = 0
    for story in STORIES:
        hearts_left = play_story(story, allow_replay=False)
        if hearts_left is None:
            # play_story returned None, so the player quit to the menu
            print("Returning to the menu. Story mode ended early.")
            return
        total += calculate_score(hearts_left)
    print(f"\nStory mode complete! Final score: {total}")


def single_level():
    print("\nChoose a story:")
    # range(len(STORIES)) gives 0, 1, 2. We show number + 1 so the player sees 1, 2, 3
    for number in range(len(STORIES)):
        print(f"  {number + 1}. {STORIES[number][TITLE]}")
    pick = get_choice("Story number: ", ["1", "2", "3"])
    # Subtract 1 to turn the player's 1-3 into a list index 0-2
    play_story(STORIES[int(pick) - 1])


#################### MENU  ####################

def show_rules():
    print("\nRULES")
    print(f"- You start each story with {MAX_HEARTS} hearts.")
    print("- A wrong answer costs a heart.")
    print("- Hints are optional.")
    print("- Finish all stages to learn what the malware was.")


def main_menu():
    print("Welcome to Virus Detective!")
    show_rules()

    while True:
        print("\nMAIN MENU")
        print("  1. Story mode (all levels, for a score)")
        print("  2. Choose a single level")
        print("  3. Quit")
        choice = get_choice("Your choice: ", ["1", "2", "3"])

        if choice == "1":
            story_mode()
        elif choice == "2":
            single_level()
        else:
            print("Thanks for playing!")
            break  # leaving the loop ends the program


# Only run the menu when this file is run directly (not when imported)
if __name__ == "__main__":
    main_menu()

