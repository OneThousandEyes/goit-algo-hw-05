import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()


def binary_search_upper_bound(arr: list[float], target: float) -> tuple[int, float | None]:
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None

    console.print(Panel(
        f"Array: {arr}\nTarget: {target}",
        title="Input data",
        expand=False
    ))

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        step = Text()
        step.append(f"Ітерація {iterations}\n", style="bold yellow")
        step.append(f"left = {left}, right = {right}, mid = {mid}\n")
        step.append(f"arr[mid] = {arr[mid]}\n\n")

        if arr[mid] >= target:
            upper_bound = arr[mid]
            step.append(
                f"{arr[mid]} ≥ {target} → оновлюємо верхню межу\n",
                style="green"
            )
            step.append("Рухаємося вліво (right = mid - 1)", style="green")
            right = mid - 1
        else:
            step.append(
                f"{arr[mid]} < {target} → шукаємо справа\n",
                style="red"
            )
            step.append("left = mid + 1", style="red")
            left = mid + 1

        console.print(Panel(step, expand=False))
        time.sleep(0.8)

    return iterations, upper_bound


def main():
    data = [0.5, 1.2, 2.8, 3.3, 4.9, 6.1, 7.7]
    target = 3.0

    result = binary_search_upper_bound(data, target)

    summary = Text()
    summary.append("Результат виконання функції\n\n", style="bold")
    summary.append("Кортеж: ", style="bold")
    summary.append(str(result), style="bold green")
    summary.append("\n\n")
    summary.append("Кількість ітерацій: ", style="cyan")
    summary.append(str(result[0]) + "\n")
    summary.append("Верхня межа: ", style="cyan")
    summary.append(
        f"{result[1]} — найменший елемент ≥ {target}"
        if result[1] is not None
        else "не знайдена"
    )

    console.print(Panel(summary, title="Final result", expand=False))


if __name__ == "__main__":
    main()
