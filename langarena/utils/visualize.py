import json

def print_log(log):
    for round_entry in log:
        print(f"\nRound {round_entry['round']}:")
        for exchange in round_entry["exchanges"]:
            print(f" - {exchange['agent']}: {exchange['response']}")