import random 

def roll_dice():
    return random.randint(1, 6)

def main():
    print("Rolling the dice...")
    result = roll_dice()
    print(f"You rolled a {result}")

if __name__ == "__main__":
    main()