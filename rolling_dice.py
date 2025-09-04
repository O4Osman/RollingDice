"""A simple dice rolling game for 2-4 players."""
import random

# Function to simulate rolling a six-sided die
def roll():
    min_value = 1
    max_value = 6
    return random.randint(min_value, max_value)

# Get number of players
while True:
    players = input('Enter the number of players (2-4): ')
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print('Please enter a number between 1 and 4.')
    else:
        print('Invalid input. Please enter a number.')


# Initialize game variables
max_score = 50
players_scores = [0 for _ in range(players)]
print(players_scores)

# Main game loop
while max(players_scores) < max_score:

    # Each player's turn
    for player_idx in range(players):
        print('Player', player_idx + 1,'turn has just started\n')
        print('Your total score is :', players_scores[player_idx])
        current_score = 0
        # Player's rolling phase
        while True:
            should_roll = input('Would you like to roll (y/n)? ').lower()
            if should_roll != 'y':
                print('Thanks for playing!')
                break
            value = roll()
            if value == 1:
                current_score = 0
                print('You rolled a 1! No points this turn.')
                break
            else:
                current_score += value
                print('You rolled a', value)

            print('Your current score is :', current_score)

        players_scores[player_idx] += current_score
        print('Your total score is :', players_scores[player_idx])

# Announce the winner
print('Player', players_scores.index(max(players_scores)) + 1, 'wins with a score of', max(players_scores))