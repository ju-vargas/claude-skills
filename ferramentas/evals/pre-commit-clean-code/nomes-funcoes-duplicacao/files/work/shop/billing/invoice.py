from datetime import date


def get_invoice(store, order):
    invoice = store.find(order["id"])
    if invoice is None:
        invoice = store.insert(
            {"order_id": order["id"], "total": order["total"], "due": order["due"], "paid": False}
        )
    return invoice


def money(value):
    negative = value < 0
    value = abs(value)
    reais = str(value // 100)
    groups = []
    while len(reais) > 3:
        groups.insert(0, reais[-3:])
        reais = reais[:-3]
    groups.insert(0, reais)
    return ("-" if negative else "") + "R$ " + ".".join(groups) + "," + str(value % 100).zfill(2)


def close_month(store, orders, mailer, today, dry_run):
    # check the orders
    valid = []
    for order in orders:
        if order["total"] <= 0:
            continue
        if order.get("canceled"):
            continue
        valid.append(order)

    # add the late fee
    total = 0
    for order in valid:
        invoice = get_invoice(store, order)
        d = (today - invoice["due"]).days  # days past the due date
        if d > 0 and not invoice["paid"]:
            invoice["total"] += invoice["total"] * 2 // 100 + d * 33
        total += invoice["total"]

    # send the report
    if dry_run:
        return total
    lines = [f"{order['id']}: {money(store.find(order['id'])['total'])}" for order in valid]
    mailer.send("finance@example.com", f"Closing {today:%m/%Y}", "\n".join(lines))
    return total
