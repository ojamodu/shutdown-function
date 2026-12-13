import random
import time

# Game settings
MIN_NUM, MAX_NUM = 1, 50
MAX_ATTEMPTS = 5
GAME_TIME_MINUTES = 25

# Generate secret number
secret = random.randint(MIN_NUM, MAX_NUM)
print(f"🎯 I'm thinking of a number between {MIN_NUM} and {MAX_NUM}.")
print(f"📜 You have {MAX_ATTEMPTS} attempts and {GAME_TIME_MINUTES} minutes to guess it.\n")

# Timer
start_time = time.time()
def time_left():
    elapsed = time.time() - start_time
    remaining = max(0, GAME_TIME_MINUTES * 60 - elapsed)
    return remaining // 60, remaining % 60

# Game loop
for attempt in range(1, MAX_ATTEMPTS + 1):
    try:
        guess = int(input(f"Guess {attempt}/{MAX_ATTEMPTS}: "))
    except ValueError:
        print("❌ Please enter a valid number.\n")
        continue

    # Check validity
    if guess < MIN_NUM or guess > MAX_NUM:
        print(f"❌ Number must be between {MIN_NUM} and {MAX_NUM}.\n")
        continue

    # Check guess
    if guess == secret:
        print(f"🎉 Correct! The number was {secret}.")
        print(f"🕒 Time left: {time_left()[0]}:{time_left()[1]}")
        break
    elif guess < secret:
        print("📉 Too low! Try higher.\n")
    else:
        print("📈 Too high! Try lower.\n")

    # Show lives left
    lives_left = MAX_ATTEMPTS - attempt
    print(f"❤️  Lives left: {lives_left}\n")

else:
    # No correct guess
    remaining_min, remaining_sec = time_left()
    print(f"❌ Out of attempts! The number was {secret}.")
    print(f"🕒 Time left: {remaining_min}:{remaining_sec}")
