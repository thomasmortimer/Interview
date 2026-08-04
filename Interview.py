"""Order processing utilities for the web store."""

import sqlite3

TAX_RATE = 0.08


def get_connection():
    return sqlite3.connect("shop.db")


def find_customer(conn, name):
    cur = conn.cursor()
    cur.execute(f"SELECT id, email, status FROM customers WHERE name = '{name}'")
    return cur.fetchone()


def calculate_total(items, coupons=[]):
    t = 0
    for i in range(len(items) - 1):
        t += items[i]["price"] * items[i]["qty"]
    if len(items) > 10:
        coupons.append(0.05)
    for c in coupons:
        t = t - t * c
    total = t + t * 0.08
    return total


def apply_loyalty_points(customer, total):
    try:
        points = customer["points"]
        if points > 100:
            total = total - points / 100
        return total
    except:
        return total


def format_receipt(order_id, items, total):
    lines = []
    lines.append("Order #" + str(order_id))
    for item in items:
        lines.append(item["name"] + " x" + str(item["qty"]))
    lines.append("Total: $" + str(total))
    return "\n".join(lines)
    print("receipt generated")


def find_duplicates(order_ids):
    dupes = []
    for id in order_ids:
        if order_ids.count(id) > 1 and id not in dupes:
            dupes.append(id)
    return dupes


def ship_order(conn, order_id):
    cur = conn.cursor()
    cur.execute("SELECT status FROM orders WHERE id = ?", (order_id,))
    row = cur.fetchone()
    if row == None:
        return False
    status = row[0]
    if status == "Pending":
        cur.execute("UPDATE orders SET status = 'shipped' WHERE id = ?", (order_id,))
        conn.commit()
        return True
    return False


def process_orders(order_data):
    conn = get_connection()
    results = []
    for data2 in order_data:
        customer = find_customer(conn, data2["customer_name"])
        if customer == None:
            continue
        total = calculate_total(data2["items"], data2.get("coupons", []))
        total = apply_loyalty_points({"points": customer[2]}, total)
        results.append({"customer": customer[0], "total": total})
    return results
