import json
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from datetime import datetime
import os

console = Console()


def main():
    username = sign_in()
    console.print(f" Welcome, [bold green]{username}[/bold green]")
    employees = load_json("employees.json")
    credits_check(username, employees)
    with open("employees.json", "w") as f:
        json.dump(employees, f, indent=4)

    products = load_json("products.json")
    balance = employees[username]["balance"]
    credit = employees[username]["credit"]
    last_reset = employees[username]["last_reset"]

    console.print(
        Panel(
            f"Balance: [bold green]{balance}[/bold green]\n"
            f"Credit: [bold red]{credit}[/bold red]\n"
            f"Last reset: [bold cyan]{last_reset}[/bold cyan]\n rest each [bold "
            f"green]30[/bold green] days",
            title="info",
        ),
    )

    console.print(
        "[bold green]select number to add to cart[/bold green]\n"
        "[bold red]ctrl + d[/bold red] [bold cyan]to exit[/bold cyan]",
    )
    show_table(build_rows(products))
    run_shop(username, products, employees)


def credits_check(username, employees):
    credit_time = employees[username]["last_reset"]
    d = datetime.strptime(credit_time, "%Y-%m-%d %H:%M")
    days = (datetime.now() - d).days
    if days >= 30:
        employees[username]["balance"] += employees[username]["credit"]
        employees[username]["last_reset"] = datetime.now().strftime("%Y-%m-%d %H:%M")


def receipt(username, payments_list):
    receipt_list = {}
    today = datetime.now().strftime("%Y-%m-%d")

    menu_table = Table(
        title=f"[bold green]{username} receipt[/bold green] ",
        header_style="bold magenta",
    )
    menu_table.add_column("#", style="cyan", justify="right")
    menu_table.add_column("Name", style="green")
    menu_table.add_column("Price", style="yellow", justify="right")
    menu_table.add_column("quantity", justify="right")
    menu_table.add_column("total", style="yellow", justify="right")
    for item in payments_list:
        if item["name"] not in receipt_list:
            receipt_list[item["name"]] = item
        else:
            receipt_list[item["name"]]["quantity"] += 1

    for i, (name, data) in enumerate(receipt_list.items(), start=1):
        data["total"] = data["quantity"] * data["price"]
        menu_table.add_row(
            str(i),
            data["name"],
            str(data["price"]),
            str(data["quantity"]),
            str(data["total"]),
        )
        os.makedirs("receipts", exist_ok=True)
    with open(f"receipts/{username} receipt {today}.json", "w") as f:
        json.dump(receipt_list, f, indent=4)
    print()
    console.print(menu_table)


def run_shop(username, products, employees):
    payments = []
    while True:
        try:
            product_number = int(input(f"select number: "))
        except ValueError:
            print("Invalid choice")
            continue
        except EOFError:
            break
        else:
            if check_choice(
                    product_number,
                    products,
                    employees,
                    username,
            ) == "Purchase successful":
                products[str(product_number)]["stock"] = (
                    products[str(product_number)]["stock"] - 1
                )
                employees[username]["balance"] -= products[str(product_number)]["price"]
                with open("employees.json", "w") as f:
                    json.dump(employees, f, indent=4)
                with open("products.json", "w") as f:
                    json.dump(products, f, indent=4)
                payments.append({
                    "name": products[str(product_number)]["name"],
                    "price": products[str(product_number)]["price"],
                    "quantity": 1,
                })

                print("balance: ", employees[username]["balance"])
                print("stock: ", products[str(product_number)]["stock"])


            else:
                print(
                    check_choice(
                        product_number,
                        products,
                        employees,
                        username,
                    ),
                )
                continue
    receipt(username, payments)


def check_choice(number, products, employees, username):
    if not 1 <= int(number) <= 10:
        return "Invalid product number"
    elif products[str(number)]["stock"] <= 0:
        return "Product is out of stock"
    elif employees[username]["balance"] < products[str(number)]["price"]:
        return "Insufficient balance"
    else:
        return "Purchase successful"


def build_rows(products):
    rows = []
    for number in products:
        rows.append([
            number,
            products[number]["name"],
            products[number]["price"],
            products[number]["stock"],
        ])
    return rows


def show_table(rows):
    menu_table = Table(title="Vending Machine", header_style="bold magenta")
    menu_table.add_column("#", style="cyan", justify="right")
    menu_table.add_column("Name", style="green")
    menu_table.add_column("Price", style="yellow", justify="right")
    menu_table.add_column("Stock", justify="right")

    for number, name, price, stock in rows:
        stock_text = str(stock) if stock > 0 else "[red]0[/red]"
        menu_table.add_row(number, name, str(price), stock_text)

    console.print(menu_table)


def load_json(path):
    try:
        with open(path, "r+") as f:
            data = json.load(f)

    except FileNotFoundError:
        sys.exit(f"File not found: {path}")

    except json.JSONDecodeError:
        sys.exit(f"File is not valid JSON: {path}")

    return data


def sign_in():
    employees = load_json("employees.json")
    for tries in range(5):
        username = input("Enter your username: ").lower().strip()
        if username not in employees and tries < 4:
            print(f"{4 - tries} tries left")
            continue
        if tries == 4:
            sys.exit("Invalid username")

        else:
            break
    for tries in range(5):
        password = input("Enter your password: ")
        if password != employees[username]["password"] and tries < 4:
            print(f"{4 - tries} tries left")
            continue
        if employees[username]["password"] == password:
            break
        if tries == 4 and employees[username]["password"] != password:
            sys.exit("Invalid password")
    return username


if __name__ == "__main__":
    main()
