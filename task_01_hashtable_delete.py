from rich.console import Console
from rich.table import Table
from rich import box

console = Console()


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        for pair in self.table[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True

        self.table[key_hash].append(key_value)
        return True

    def get(self, key):
        key_hash = self.hash_function(key)
        for pair in self.table[key_hash]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        key_hash = self.hash_function(key)

        for i, pair in enumerate(self.table[key_hash]):
            if pair[0] == key:
                del self.table[key_hash][i]
                return True

        return False
    

def show_table(h, title):
    t = Table(title=title, box=box.SIMPLE)
    t.add_column("Bucket", justify="right")
    t.add_column("Вміст")

    for i, bucket in enumerate(h.table):
        if bucket:
            content = ", ".join(f"{k} → {v}" for k, v in bucket)
        else:
            content = "-"
        t.add_row(str(i), content)

    console.print(t)


def main():
    h = HashTable(5)

    console.print("[bold]1) Додаємо елементи[/bold]")
    h.insert("apple", 10)
    h.insert("orange", 20)
    h.insert("banana", 30)
    show_table(h, "Стан після insert")

    console.print("[bold]2) Читаємо значення[/bold]")
    console.print(f"apple  → {h.get('apple')}")
    console.print(f"orange → {h.get('orange')}")
    console.print(f"banana → {h.get('banana')}")

    console.print("\n[bold]3) Видаляємо ключ 'orange'[/bold]")
    h.delete("orange")
    show_table(h, "Стан після delete")

    console.print(f"orange → {h.get('orange')}  (ключ не знайдено)")


if __name__ == "__main__":
    main()
