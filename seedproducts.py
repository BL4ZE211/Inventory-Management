
import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiZGY4MzQ1YTItOGQ2Yy00M2M2LTkxNzAtZjk5NDIzYzhjNTJlIiwicm9sZSI6ImFkbWluIiwiZXhwIjoxNzk1OTY1MjEwfQ.IQPTAclWdnyO--er4PHgmLRTWZwgeWGgOTCqr2Z-72s"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

categories = {
    "ELECTRONICS": "6ce70e9b-43bc-4b3b-9f1a-ff4056edfff3",
    "BEAUTY": "6c2549d8-8abd-4626-99e9-3be66614a554"
}

products = [
    # ELECTRONICS
    ("Samsung Galaxy S24", "Samsung flagship smartphone", 79999, 20, "ELECTRONICS"),
    ("Sony Wireless Headphones", "Noise cancelling headphones", 12999, 30, "ELECTRONICS"),
    ("Dell Wireless Mouse", "Ergonomic wireless mouse", 899, 50, "ELECTRONICS"),
    ("Apple MacBook Air", "Apple M-series laptop", 99999, 10, "ELECTRONICS"),
    ("OnePlus Smart TV", "4K Ultra HD Smart TV", 34999, 15, "ELECTRONICS"),

    # BEAUTY
    ("Lakme Foundation", "Long lasting liquid foundation", 599, 40, "BEAUTY"),
    ("Nivea Moisturizer", "Daily moisturizing cream", 299, 60, "BEAUTY"),
    ("Maybelline Mascara", "Waterproof volumizing mascara", 499, 35, "BEAUTY"),
    ("Minimalist Vitamin C Serum", "Vitamin C face serum", 699, 25, "BEAUTY"),
    ("Dove Shampoo", "Daily care nourishing shampoo", 349, 45, "BEAUTY"),

# ADDITIONAL ELECTRONICS
("HP Pavilion Laptop", "Intel Core i5 laptop with 16GB RAM", 64999, 12, "ELECTRONICS"),
("Logitech Keyboard", "Wireless mechanical keyboard", 2499, 35, "ELECTRONICS"),
("boAt Rockerz 450", "Bluetooth wireless headphones", 1499, 40, "ELECTRONICS"),
("Samsung 1TB SSD", "Portable external solid state drive", 8999, 18, "ELECTRONICS"),
("Canon EOS 1500D", "Digital DSLR camera", 38999, 8, "ELECTRONICS"),
("Apple AirPods Pro", "Wireless noise cancelling earbuds", 24999, 15, "ELECTRONICS"),
("Realme Power Bank", "20000mAh fast charging power bank", 1999, 30, "ELECTRONICS"),
("LG Double Door Refrigerator", "260L frost free refrigerator", 32999, 7, "ELECTRONICS"),
("JBL Bluetooth Speaker", "Portable wireless Bluetooth speaker", 3499, 25, "ELECTRONICS"),
("Mi Smart Band 8", "Fitness and activity tracking smart band", 2499, 20, "ELECTRONICS"),
("TP-Link WiFi Router", "Dual band wireless router", 1899, 22, "ELECTRONICS"),
("Acer Gaming Monitor", "27 inch Full HD gaming monitor", 15999, 10, "ELECTRONICS"),
("Philips Electric Kettle", "1.5L stainless steel electric kettle", 1299, 28, "ELECTRONICS"),
("Portronics USB Hub", "7-in-1 USB Type-C hub", 1799, 32, "ELECTRONICS"),
("Epson EcoTank Printer", "Wireless all-in-one ink tank printer", 15999, 6, "ELECTRONICS"),

# ADDITIONAL BEAUTY
("Cetaphil Gentle Cleanser", "Gentle daily face cleanser", 399, 45, "BEAUTY"),
("Neutrogena Sunscreen", "SPF 50 sun protection lotion", 549, 38, "BEAUTY"),
("The Ordinary Niacinamide", "10 percent niacinamide face serum", 699, 30, "BEAUTY"),
("Mamaearth Face Wash", "Vitamin C daily face wash", 249, 50, "BEAUTY"),
("Plum Green Tea Toner", "Alcohol-free green tea toner", 390, 32, "BEAUTY"),
("Biotique Hair Oil", "Nourishing botanical hair oil", 299, 42, "BEAUTY"),
("L'Oreal Paris Conditioner", "Smoothening hair conditioner", 449, 35, "BEAUTY"),
("Himalaya Neem Face Pack", "Purifying neem face pack", 180, 40, "BEAUTY"),
("Maybelline Lipstick", "Matte finish long lasting lipstick", 499, 28, "BEAUTY"),
("Lakme Kajal", "Long lasting black eye kajal", 250, 45, "BEAUTY"),
("Dove Body Lotion", "Deep moisturizing body lotion", 399, 36, "BEAUTY"),
("Garnier Micellar Water", "Makeup removing cleansing water", 349, 30, "BEAUTY"),
("Nivea Lip Balm", "Moisturizing lip care balm", 150, 55, "BEAUTY"),
("WOW Aloe Vera Gel", "Pure aloe vera soothing gel", 299, 33, "BEAUTY"),
("Tresemme Keratin Shampoo", "Keratin smooth shampoo", 399, 40, "BEAUTY")

]

for name, description, price, quantity, category in products:

    payload = {
        "name": name,
        "description": description,
        "price": price,
        "quantity": quantity,
        "category_id": categories[category]
    }

    response = requests.post(
        f"{BASE_URL}/product/",
        json=payload,
        headers=headers
    )

    if response.status_code in (200, 201):
        print(f"SUCCESS: {name}")
    else:
        print(f"FAILED: {name}")
        print(response.status_code, response.text)
