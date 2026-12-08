import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    events = []

    idx = 1
    for _ in range(n):
        start = int(input_data[idx])
        end = int(input_data[idx + 1])
        idx += 2
        events.append((start, -1))
        events.append((end, 1))

    events.sort()

    current_calls = 0
    max_calls = 0
    best_time = 0

    for time, event_type in events:
        if event_type == -1:
            current_calls += 1
            if current_calls > max_calls:
                max_calls = current_calls
                best_time = time
        else:
            current_calls -= 1

    print(best_time)

if __name__ == "__main__":
    solve()