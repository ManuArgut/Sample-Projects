
import random


def spin_row():
    symbols = ['🍒', '🔔', '⭐', '🍋', '🍉']

    return [random.choice(symbols) for _ in range(3)]


def print_row(row):
    print("***********")
    print(" | ".join(row))
    print("***********")


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🔔':
            return bet * 4
        elif row[0] == '⭐':
            return bet * 5
        elif row[0] == '🍋':
            return bet * 6
        elif row[0] == '🍉':
            return bet * 7

    return 0


def main():

    print("************************")
    print("Welcome to Python slots!")
    print("************************")

    print("Syombols: 🍒🔔⭐🍋🍉")
    balance = 100

    while balance > 0:
        print(f"Current balance: {balance}")
        bet = input("Place your bet: ")
        if not bet.isdigit():
            print("Please Enter a Number!")
            continue

        bet = int(bet)

        if bet <= 0:
            print("Bet must be greater than 0!")
            continue
        if bet > balance:
            print("Insufficient Funds!")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning...")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"Congradulations you won: ${payout}")
        else:
            print("Sorry You lost! Try Again?")

        balance += payout

        play_again = input("Would you like to spin again? (Y/N): ").upper()
        if play_again != 'Y':
            break

    print("**************************************")
    print(f"GAME OVER! Your balance is: {balance}")
    print("**************************************")


if __name__ == '__main__':
    main()
