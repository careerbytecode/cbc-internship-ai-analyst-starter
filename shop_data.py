"""Practice data of the AI Data Analyst internship (CareerByteCode). Plain Python 3, nothing to install.
Every set (1-20) is another small business with its own 6 months of orders. The data is made from the set number,
so you, your trainer and Colab always get exactly the same rows."""
import csv, os, random

SHOPS = [
    ("Anna Bakery", "Chennai", "bakery", ["Bread", "Cakes", "Cookies", "Drinks"]),
    ("Kumar Mobiles", "Madurai", "phone shop", ["Phones", "Covers", "Chargers", "Repairs"]),
    ("Green Leaf Cafe", "Bengaluru", "cafe", ["Coffee", "Tea", "Snacks", "Meals"]),
    ("Sri Textiles", "Coimbatore", "clothes shop", ["Sarees", "Shirts", "Kids", "Towels"]),
    ("Book Nook", "Pune", "book shop", ["Novels", "Exam books", "Kids books", "Stationery"]),
    ("Fresh Mart", "Hyderabad", "grocery", ["Vegetables", "Fruits", "Dairy", "Rice"]),
    ("Spark Electricals", "Kochi", "electrical shop", ["Bulbs", "Fans", "Wires", "Switches"]),
    ("Glow Salon", "Mumbai", "salon", ["Haircut", "Facial", "Colour", "Spa"]),
    ("Fit Zone", "Delhi", "gym", ["Monthly pass", "Day pass", "Personal training", "Supplements"]),
    ("Paws Pet Store", "Jaipur", "pet shop", ["Dog food", "Cat food", "Toys", "Grooming"]),
    ("Toy Planet", "Lucknow", "toy shop", ["Puzzles", "Dolls", "Cars", "Board games"]),
    ("Sweet Spot", "Kolkata", "sweet shop", ["Rasgulla", "Sandesh", "Laddu", "Namkeen"]),
    ("Print Hub", "Ahmedabad", "print shop", ["Copies", "Banners", "Cards", "Binding"]),
    ("Cycle World", "Mysuru", "cycle shop", ["Cycles", "Parts", "Repairs", "Helmets"]),
    ("Herbal Care", "Trichy", "pharmacy", ["Medicines", "Herbal", "Baby care", "Devices"]),
    ("Pizza Corner", "Chandigarh", "pizza shop", ["Pizza", "Sides", "Drinks", "Desserts"]),
    ("Shoe Box", "Indore", "shoe shop", ["Sports", "Formal", "Sandals", "Socks"]),
    ("Craft Studio", "Goa", "art shop", ["Paints", "Canvas", "Brushes", "Classes"]),
    ("Tech Fix", "Vizag", "laptop repair", ["Repairs", "RAM", "SSD", "Cleaning"]),
    ("Flower Bay", "Puducherry", "florist", ["Bouquets", "Garlands", "Plants", "Decoration"]),
]
MONTHS = ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"]
CHANNELS = ["Shop", "WhatsApp", "Website"]
COLS = ["order_id", "date", "customer", "category", "qty", "price", "channel"]


def shop(s):
    s = max(1, min(20, int(s)))
    n, c, k, cats = SHOPS[s - 1]
    return {"set": s, "biz": n, "city": c, "kind": k, "cats": cats}


def raw_rows(s):
    """The orders as the shop typed them: with 3 kinds of mistakes to clean on Day 2."""
    sh = shop(s); r = random.Random(1000 + sh["set"])
    base = {c: 40 + 35 * i + r.randint(0, 30) for i, c in enumerate(sh["cats"])}
    rows, oid = [], 1000 * sh["set"]
    for mi, m in enumerate(MONTHS):
        for _ in range(38 + 4 * mi + r.randint(0, 6)):
            oid += 1
            cat = sh["cats"][r.randint(0, 3)]
            day = r.randint(1, 28)
            rows.append([str(oid), f"{m}-{day:02d}", f"C{(r.randint(1, 30) if r.random() < 0.3 else r.randint(31, 400)):03d}", cat, str(r.randint(1, 4)),
                         str(base[cat] + r.randint(-10, 10)), CHANNELS[r.randint(0, 2)]])
    for i in (5, 40, 90, 150):            # 1) duplicate rows (typed twice)
        rows.insert(i + 1, list(rows[i]))
    for i in (12, 77, 133):               # 2) missing quantity
        rows[i][4] = ""
    for i in (20, 60):                    # 3) price typed with "Rs " in front ...
        rows[i][5] = "Rs " + rows[i][5]
    for i in (120, 180):                  # ... or with paise (.00)
        rows[i][5] = rows[i][5] + ".00"
    return rows


def write_csv(s, path="data/sales.csv"):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(raw_rows(s))
    return path


def clean_rows(s):
    """Day 2's cleaning, as a helper for later days: no duplicates, no missing qty, price as a number."""
    seen, out = set(), []
    for r in raw_rows(s):
        if tuple(r) in seen or r[4] == "":
            continue
        seen.add(tuple(r))
        price = int(float(r[5].replace("Rs", "").strip()))
        out.append({"order_id": int(r[0]), "date": r[1], "month": r[1][:7], "customer": r[2], "category": r[3],
                    "qty": int(r[4]), "price": price, "amount": int(r[4]) * price, "channel": r[6]})
    return out
