import sys


def solve_internet(lines: list[str]) -> tuple[int, list[int]]:
    clean_lines = [line.strip() for line in lines if line.strip()]
    if not clean_lines:
        return 0, []

    n = int(clean_lines[0])
    islands = [0] * n
    next_island_id = 1

    # Шаги 3–6: обработка рёбер
    for line in clean_lines[1:]:
        u_str, v_str = line.split()
        u = int(u_str) - 1
        v = int(v_str) - 1

        id_u = islands[u]
        id_v = islands[v]

        if id_u == 0 and id_v == 0:
            islands[u] = next_island_id
            islands[v] = next_island_id
            next_island_id += 1
        elif id_u != 0 and id_v == 0:
            islands[v] = id_u
        elif id_u == 0 and id_v != 0:
            islands[u] = id_v
        elif id_u != id_v:
            for i in range(n):
                if islands[i] == id_v:
                    islands[i] = id_u

    # Шаг 7: оставшиеся свободные вершины (равные 0) нумеруем по очереди
    for i in range(n):
        if islands[i] == 0:
            islands[i] = next_island_id
            next_island_id += 1

    components_count = len(set(islands))
    edges_to_add = components_count - 1
    return edges_to_add, islands


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            input_lines = f.readlines()
    else:
        print("Введите N и рёбра (по завершении нажмите Ctrl+D в Linux/macOS или Ctrl+Z и Enter в Windows):")
        input_lines = sys.stdin.readlines()

    answer, result_array = solve_internet(input_lines)
    print(f"Необходимо добавить рёбер: {answer}")
    if len(result_array) <= 50:
        print(f"Массив островков: {result_array}")