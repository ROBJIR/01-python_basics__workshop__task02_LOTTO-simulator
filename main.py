# import sys
# configurations
# sys.path.append("cfg")
# libraries
# sys.path.append("lib")
# configurations for application
from cfg.application import *
# library for workshops' tasks
from lib.workshop import *
#
from random import randint
#
# constants
NUMBER_OF_BET_NUMBERS=6
BET_NUMBERS_LIMIT_LOWER=1
BET_NUMBERS_LIMIT_UPPER=49
#
def bet_numbers(number_of_bet_numbers: int, bet_numbers_limit_lower: int, bet_numbers_limit_upper: int) -> list:
    bet_numbers=[]
    print(f"You have to bet {number_of_bet_numbers} numbers:")
    for i in range(number_of_bet_numbers):
        while True:
            try:
                enter_value = int(input(f" #{i+1} - Enter the Bet number: "))
                if bet_numbers_limit_lower > enter_value or enter_value > bet_numbers_limit_upper:
                    print(f" #{i+1} ... Number must be in range: {bet_numbers_limit_lower} - {bet_numbers_limit_upper}")
                else:
                    if enter_value in bet_numbers:
                        print(f" #{i + 1} ... Number {enter_value} has already been entered.")
                    else:
                        bet_numbers.append(enter_value)
                        # print(bet_numbers)
                        break
            except ValueError:
                print(f" #{i+1} ... Your input it's not a number!")
    bet_numbers.sort()
    return bet_numbers

def lottery_numbers(number_of_bet_numbers: int, bet_numbers_limit_lower: int, bet_numbers_limit_upper: int) -> list:
    lottery_numbers = []
    for i in range(number_of_bet_numbers):
        while True:
            random_number=randint(bet_numbers_limit_lower, bet_numbers_limit_upper)
            if not random_number in lottery_numbers:
                lottery_numbers.append(random_number)
                break
    lottery_numbers.sort()
    return lottery_numbers

def print_list_of_numbers(list_of_numbers: list) -> str:
    str_of_numbers = ", ".join(str(number) for number in sorted(list_of_numbers))
    return str_of_numbers

def compare_winning_numbers(lottery_numbers: list, bet_numbers: list) -> int:
    matches=0
    for lottery_number in lottery_numbers:
        if lottery_number in bet_numbers:
            matches+=1
    return matches

def compare_winning_text(lottery_numbers: list, bet_numbers: list) -> str:
    winning_text =""
    if compare_winning_numbers(lottery_numbers, bet_numbers) > 2:
        winning_text="... You are a winner"
    return winning_text
"""
def guess_number (random_number: int):
    while True:
        your_number = enter_value()
        if your_number>random_number:
            print("Too big!")
        elif your_number<random_number:
            print("Too small!")
        else:
            print("You win!")
            break
    return
"""
# main
print(60*"-"+"\n"+f"{CFG_APP_CODE}"+"\n"+60*"-")


bet_numbers=bet_numbers(NUMBER_OF_BET_NUMBERS,BET_NUMBERS_LIMIT_LOWER,BET_NUMBERS_LIMIT_UPPER)
# print(bet_numbers)
print(f"Bet Numbers:       {print_list_of_numbers(bet_numbers)}")
lottery_numbers=lottery_numbers(NUMBER_OF_BET_NUMBERS,BET_NUMBERS_LIMIT_LOWER,BET_NUMBERS_LIMIT_UPPER)
# print(lottery_numbers)
print(f"Lottery Numbers:   {print_list_of_numbers(lottery_numbers)}")
print(f"Number of Matches: {str(compare_winning_numbers(lottery_numbers, bet_numbers))} {compare_winning_text(lottery_numbers, bet_numbers)}")

print("--- end "+52*"-")