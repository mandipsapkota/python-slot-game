import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1
ROWS = 3
COLS = 3

symbol_count = {
    "A":2,
    "B":4,
    "C":6,
    "D":8
}

symbol_values = {
    "A":4,
    "B":3,
    "C":2,
    "D":1
}

def get_slot_machine_spin(rows,cols,symbols):
    all_symbols = []
    for symbol,count in symbols.items():
        for _ in range(count):
            all_symbols.append(symbol)
    
    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)

    return columns

def print_slot_machine(columns):
    for row in range(len(columns)):
        for i,column in enumerate(columns):
            if i != len(columns) - 1 :
                print(column[row],end="|")
            else:
                print(column[row])


def deposit():
    while True:
        try:
            amount = int(input("How much dollar do you want to input?"))
            if amount>0:
                return amount
            else:
                print("Enter a positive amount.")
        except:
            print("Enter a valid number.")

def get_number_of_lines():
    while True:
        try:
            lines = int(input(f"Enter no of lines to bet on ( 1 to {MAX_LINES}) : "))
            if 1<=lines<=MAX_LINES:
                return lines
            else:
                print("Enter valid number of lines.")
        except:
            print("Enter a number.")

def get_bet():
    while True:
        try:
            amount = int(input(f"What amount would you like to bet:"))
            if MIN_BET<=amount<=MAX_BET:
                return amount
            else:
                print(f"Amount must be between {MIN_BET} and {MAX_BET}")
        except:
            print("Enter a number.")

def check_winnings(columns,lines,bet,values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check :
                break
        else:
            winnings += values[symbol]*bet
            winning_lines.append(line+1)
    return winnings,winning_lines 

def spin(balance:int):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet*lines

        if total_bet>balance:
            print(f'You donot have the required amount to bet. Your balance is {balance}')
        else:
            break

    print(f"You are betting ${bet} on {lines}. The total bet = ${bet*lines}.")

    slots = get_slot_machine_spin(ROWS,COLS,symbol_count)
    print_slot_machine(slots)
    winnings,winning_lines = check_winnings(slots,lines, bet,symbol_values)
    print(f"You won {winnings} on lines:",*winning_lines)
    return winnings - total_bet

def main():
    balance = deposit()
    while True:
        if balance>1:
            print(f"Current balance is ${balance}")
            answer = input("Press any button to spin and q to quit:")
            if answer == "q":
                break
            balance += spin(balance)
        else:
            print("Budget exhaused")
            break

    print(f"You left with ${balance}")

    
if __name__ == "__main__":
    main()