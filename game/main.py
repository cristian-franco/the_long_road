import random
from playerCharacter import PlayerCharacter
from character import Character
from road import Road
import time
from rich.console import Console

def take_user_input(pc: PlayerCharacter) -> bool:
    print("What will you do?")
    user_input = input()

    if user_input.lower() == "exit":
        return True
    elif user_input.lower() == "check stats":
        pc.print_stats()
        return False
    else:
        print("...")
        time.sleep(1)
        print("...")
        time.sleep(1)
        print("...")
        return False

def event_cycle():
    event_num = random.randint(1, 100)

    if 0 < event_num <= 15:
        # random battle
        print("Random Battle!\n")
        # battle = battle.random_battle()
    elif 15 < event_num <= 50:
        print("Random Event\n")
    elif 50 < event_num <= 75:
        print("You meet: Random NPC\n")
        character = Character()
        character.print_stats()
    else:
        print("Nothing happens")

def main():
    print(
        "Welcome to\n" +
        "THE LONG ROAD\n" +
        "----------------------"
        "\n"
        "20 stops to freedom...\n"
    )
    road = Road()
    print(f"Current stops: {road.get_stop_counter()}")
    # console = Console(force_terminal=True)
    # console.print("[bold red]You have died![/bold red]")

    pc = PlayerCharacter()
    pc.print_stats()

    while True:
        if take_user_input(pc):
            return
        event_cycle()


if __name__ == '__main__':
    main()