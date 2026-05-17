import time
import random
from b_tree import BTree


def generate_data(n=10000):
    return [random.randint(1, 1000000) for _ in range(n)]


def measure_insertion(btree, data, verbose=True):
    insert_times = []
    insert_steps = []

    if verbose:
        print("\n[1] Вставка 10000 элементов...")

    for idx, val in enumerate(data):
        start = time.perf_counter()
        steps = btree.insert(val)
        end = time.perf_counter()
        insert_times.append(end - start)
        insert_steps.append(steps)

        if verbose and (idx + 1) % 2000 == 0:
            print(f"  Вставлено {idx + 1} элементов...")

    avg_insert_time = sum(insert_times) / len(insert_times)
    avg_insert_steps = sum(insert_steps) / len(insert_steps)

    return avg_insert_time, avg_insert_steps


def measure_search(btree, data, sample_size=100, verbose=True):
    search_elements = random.sample(data, sample_size)
    search_times = []
    search_steps = []
    found = 0

    if verbose:
        print(f"\n[2] Поиск {sample_size} случайных элементов...")

    for val in search_elements:
        start = time.perf_counter()
        if btree.search(val):
            found += 1
        end = time.perf_counter()
        search_times.append(end - start)
        search_steps.append(btree.steps)

    avg_search_time = sum(search_times) / len(search_times)
    avg_search_steps = sum(search_steps) / len(search_steps)

    if verbose:
        print(f"  Найдено: {found} из {sample_size}")

    return avg_search_time, avg_search_steps, found


def measure_deletion(btree, data, sample_size=1000, verbose=True):
    delete_elements = random.sample(data, sample_size)
    delete_times = []
    delete_steps = []
    deleted = 0

    if verbose:
        print(f"\n[3] Удаление {sample_size} случайных элементов...")

    for val in delete_elements:
        start = time.perf_counter()
        if btree.delete(val):
            deleted += 1
        end = time.perf_counter()
        delete_times.append(end - start)
        delete_steps.append(btree.steps)

    avg_delete_time = sum(delete_times) / len(delete_times)
    avg_delete_steps = sum(delete_steps) / len(delete_steps)

    if verbose:
        print(f"  Удалено: {deleted} из {sample_size}")

    return avg_delete_time, avg_delete_steps, deleted


def print_results(avg_insert_time, avg_insert_steps,
                  avg_search_time, avg_search_steps,
                  avg_delete_time, avg_delete_steps, height, t):
    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ ЭКСПЕРИМЕНТА")
    print("=" * 50)
    print(f"\n  Вставка (10000 элементов):")
    print(f"    Время: {avg_insert_time:.8f} с")
    print(f"    Шаги:  {avg_insert_steps:.2f}")
    print(f"\n  Поиск (100 элементов):")
    print(f"    Время: {avg_search_time:.8f} с")
    print(f"    Шаги:  {avg_search_steps:.2f}")
    print(f"\n  Удаление (1000 элементов):")
    print(f"    Время: {avg_delete_time:.8f} с")
    print(f"    Шаги:  {avg_delete_steps:.2f}")
    print(f"\n  Характеристики дерева:")
    print(f"    Высота: {height}")
    print(f"    Степень t: {t}")


def save_results(filename, avg_insert_time, avg_insert_steps,
                 avg_search_time, avg_search_steps,
                 avg_delete_time, avg_delete_steps, height, t):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("B-TREE РЕЗУЛЬТАТЫ ЭКСПЕРИМЕНТА\n")
        f.write("=" * 50 + "\n")
        f.write(f"\nВставка (10000 элементов):\n")
        f.write(f"  Время: {avg_insert_time:.8f} с\n")
        f.write(f"  Шаги:  {avg_insert_steps:.2f}\n")
        f.write(f"\nПоиск (100 элементов):\n")
        f.write(f"  Время: {avg_search_time:.8f} с\n")
        f.write(f"  Шаги:  {avg_search_steps:.2f}\n")
        f.write(f"\nУдаление (1000 элементов):\n")
        f.write(f"  Время: {avg_delete_time:.8f} с\n")
        f.write(f"  Шаги:  {avg_delete_steps:.2f}\n")
        f.write(f"\nХарактеристики дерева:\n")
        f.write(f"  Высота: {height}\n")
        f.write(f"  Степень t: {t}\n")


def run_experiment(t=3, data_size=10000, search_size=100, delete_size=1000):
    print("B-TREE ЭКСПЕРИМЕНТ")
    print("=" * 50)

    data = generate_data(data_size)

    btree = BTree(t=t)

    avg_insert_time, avg_insert_steps = measure_insertion(btree, data, verbose=True)
    avg_search_time, avg_search_steps, _ = measure_search(btree, data, search_size, verbose=True)
    avg_delete_time, avg_delete_steps, _ = measure_deletion(btree, data, delete_size, verbose=True)

    height = btree.get_height()

    print_results(avg_insert_time, avg_insert_steps,
                  avg_search_time, avg_search_steps,
                  avg_delete_time, avg_delete_steps, height, t)

    save_results("results.txt", avg_insert_time, avg_insert_steps,
                 avg_search_time, avg_search_steps,
                 avg_delete_time, avg_delete_steps, height, t)

    return {
        'insert_time': avg_insert_time,
        'insert_steps': avg_insert_steps,
        'search_time': avg_search_time,
        'search_steps': avg_search_steps,
        'delete_time': avg_delete_time,
        'delete_steps': avg_delete_steps,
        'height': height
    }


if __name__ == "__main__":
    random.seed(42)
    run_experiment()