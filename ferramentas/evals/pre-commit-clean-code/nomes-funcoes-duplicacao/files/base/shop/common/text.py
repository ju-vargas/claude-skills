def as_brl(cents):
    whole, rest = divmod(abs(cents), 100)
    sign = "-" if cents < 0 else ""
    grouped = f"{whole:,}".replace(",", ".")
    return f"{sign}R$ {grouped},{rest:02d}"


def slugify(title):
    return "-".join(title.lower().split())
