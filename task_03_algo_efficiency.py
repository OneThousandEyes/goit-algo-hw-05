import timeit
from pathlib import Path

from rich.console import Console
from rich.table import Table
from rich import box


console = Console()

# ----------------------------
# Шляхи до файлів
# ----------------------------
BASE_DIR = Path(__file__).resolve().parent
FILE_1 = BASE_DIR / "стаття 1.txt"
FILE_2 = BASE_DIR / "стаття 2.txt"

# ----------------------------
# ЩО САМЕ ШУКАЄМО
# ----------------------------
EXISTING_PATTERN = "Двійковий або логарифмічний пошук часто використовується через швидкий час пошуку."                     # для FILE_1
EXISTING_PATTERN_2 = "Розмір блоку розгорнутого списку впливає на швидкість роботи і на об’єм використаної пам’яті."        # для FILE_2
FAKE_PATTERN = "ЦЬОГО_ПІДРЯДКА_НЕ_МАЄ_В_ТЕКСТІ"


def compute_lps(pattern):
    """Обчислити масив Longest Prefix Suffix для алгоритму КМП."""
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(main_string, pattern):
    """Пошук підрядка за алгоритмом КМП."""
    if pattern == "":
        return 0

    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1


def build_shift_table(pattern):
    """Створити таблицю зсувів для алгоритму Боєра–Мура."""
    table = {}
    length = len(pattern)

    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1

    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    """Пошук підрядка за алгоритмом Боєра–Мура."""
    if pattern == "":
        return 0

    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


def polynomial_hash(s, base=256, modulus=101):
    """Повертає поліноміальний хеш рядка s."""
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp_search(main_string, substring):
    if substring == "":
        return 0

    substring_length = len(substring)
    main_string_length = len(main_string)

    base = 256
    modulus = 101

    if substring_length > main_string_length:
        return -1

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)
    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i + substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


def measure(func, text, pattern, number=200, repeat=5):
    """Вимірює час виконання функції пошуку підрядка."""
    timer = timeit.Timer(lambda: func(text, pattern))
    runs = timer.repeat(repeat=repeat, number=number)
    best_seconds = min(runs) / number
    return best_seconds * 1000  # мс на 1 виклик


def benchmark_one_text(text, title, existing_pattern):
    """Бенчмарк алгоритмів пошуку підрядка для одного тексту."""
    console.rule(f"[bold]{title}[/bold]")

    console.print("[bold cyan]Існуючий підрядок:[/bold cyan]", existing_pattern)
    console.print("[bold magenta]Вигаданий підрядок:[/bold magenta]", FAKE_PATTERN)

    if existing_pattern not in text:
        console.print("[red]⚠ УВАГА: існуючий підрядок НЕ знайдено в тексті![/red]\n")

    algorithms = [
        ("Boyer–Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin–Karp", rabin_karp_search),
    ]

    table = Table(title="Час виконання", box=box.ROUNDED)
    table.add_column("Алгоритм")
    table.add_column("Існує (мс)", justify="right")
    table.add_column("Вигаданий (мс)", justify="right")

    results = {}

    for name, func in algorithms:
        t_exist = measure(func, text, existing_pattern)
        t_fake = measure(func, text, FAKE_PATTERN)

        results[name] = (t_exist, t_fake)
        table.add_row(name, f"{t_exist:.4f}", f"{t_fake:.4f}")

    console.print(table)

    best_exist = min(results.items(), key=lambda x: x[1][0])[0]
    best_fake = min(results.items(), key=lambda x: x[1][1])[0]

    console.print(f"[bold]Найшвидший (існуючий):[/bold] {best_exist}")
    console.print(f"[bold]Найшвидший (вигаданий):[/bold] {best_fake}\n")

    return results


def main():
    text1 = FILE_1.read_text(encoding="utf-8", errors="ignore")
    text2 = FILE_2.read_text(encoding="utf-8", errors="ignore")

    res1 = benchmark_one_text(text1, "Стаття 1", EXISTING_PATTERN)
    res2 = benchmark_one_text(text2, "Стаття 2", EXISTING_PATTERN_2)

    console.rule("[bold]Загальний висновок[/bold]")

    total = {}
    for algo in res1:
        total[algo] = sum(res1[algo]) + sum(res2[algo])

    best_overall = min(total.items(), key=lambda x: x[1])[0]
    console.print(f"[bold green]Найшвидший загалом:[/bold green] {best_overall}")


if __name__ == "__main__":
    main()
