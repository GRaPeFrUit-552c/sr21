import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

pen_types = []
num_sold_list = []
cost_price_list = []
selling_price_list = []

def add_pen():
    name = entry_name.get()
    try:
        qty = int(entry_qty.get())
        cp = float(entry_cp.get())
        sp = float(entry_sp.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")
        return

    if name == "":
        messagebox.showerror("Error", "Pen name cannot be empty.")
        return

    pen_types.append(name)
    num_sold_list.append(qty)
    cost_price_list.append(cp)
    selling_price_list.append(sp)

    listbox.insert(tk.END, f"{name} | Sold: {qty} | CP: {cp} | SP: {sp}")

    entry_name.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_cp.delete(0, tk.END)
    entry_sp.delete(0, tk.END)


def show_graphs():
    if len(pen_types) < 3:
        messagebox.showerror("Error", "Enter at least 3 pen types.")
        return

    profits = [(sp - cp) * qty for qty, cp, sp in zip(num_sold_list, cost_price_list, selling_price_list)]
    total_profit = sum(profits)

    plt.figure(figsize=(15, 5))

    # --- Bar Chart ---
    plt.subplot(1, 3, 1)
    plt.bar(pen_types, profits, color='teal')
    plt.title("Profit per Pen Type")
    plt.xlabel("Pen Type")
    plt.ylabel("Profit")
    plt.grid(axis='y')

    # --- Pie Chart ---
    plt.subplot(1, 3, 2)
    if total_profit > 0:
        plt.pie(profits, labels=pen_types, autopct='%1.1f%%')
        plt.title("Profit Share")
    else:
        plt.text(0.5, 0.5, "Total profit is zero or negative.\nPie chart not meaningful.",
                 ha='center', va='center')
        plt.axis('off')

    # --- BONUS: 5-Year Projection Line Graph ---
    plt.subplot(1, 3, 3)
    growth_rate = 0.05
    years = [1, 2, 3, 4, 5]
    projected = []

    current = total_profit
    for _ in years:
        projected.append(current)
        current *= (1 + growth_rate)

    plt.plot(years, projected, marker='o', color='purple')
    plt.title("5-Year Profit Projection (5% Growth)")
    plt.xlabel("Year")
    plt.ylabel("Projected Profit")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Pen Profit Calculator")

tk.Label(root, text="Pen Name:").grid(row=0, column=0)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1)

tk.Label(root, text="Quantity Sold:").grid(row=1, column=0)
entry_qty = tk.Entry(root)
entry_qty.grid(row=1, column=1)

tk.Label(root, text="Cost Price:").grid(row=2, column=0)
entry_cp = tk.Entry(root)
entry_cp.grid(row=2, column=1)

tk.Label(root, text="Selling Price:").grid(row=3, column=0)
entry_sp = tk.Entry(root)
entry_sp.grid(row=3, column=1)

btn_add = tk.Button(root, text="Add Pen Type", command=add_pen)
btn_add.grid(row=4, column=0, columnspan=2, pady=10)

listbox = tk.Listbox(root, width=50)
listbox.grid(row=5, column=0, columnspan=2)

btn_graph = tk.Button(root, text="Show Graphs", command=show_graphs)
btn_graph.grid(row=6, column=0, columnspan=2, pady=10)

root.mainloop()


