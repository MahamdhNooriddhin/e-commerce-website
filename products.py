import random

CATEGORIES = [
    "Electronics",
    "Accessories",
    "Audio",
    "Peripherals",
    "Smart Devices",
    "Office",
]

EMOJI_BY_CATEGORY = {
    "Electronics": "💻",
    "Accessories": "🎒",
    "Audio": "🎧",
    "Peripherals": "🖱️",
    "Smart Devices": "📱",
    "Office": "🖨️",
}

BASE_NAMES = [
    "Laptop",
    "Smartphone",
    "Headphones",
    "Keyboard",
    "Gaming Mouse",
    "Smartwatch",
    "Bluetooth Speaker",
    "Monitor",
    "External SSD",
    "Webcam",
    "Tablet",
    "Power Bank",
    "Router",
    "USB Hub",
    "Microphone",
]

BASE_VARIANTS = [
    'Basic edition',
    'Pro edition',
    'Ultra edition',
    'Gaming series',
    'Business series',
    'Student pack',
    'Creator pack',
]

def make_product(i: int) -> dict:
    base_name = random.choice(BASE_NAMES)
    category = random.choice(CATEGORIES)
    variant_suffix = random.choice(BASE_VARIANTS)

    # Price between 500 and 80,000 with some variation
    base_price = random.randint(500, 80000)
    price = base_price - (base_price % 50)

    rating = round(random.uniform(3.8, 5.0), 1)
    reviews = random.randint(5, 500)

    is_hot = (i % 7 == 0) or (rating > 4.6)
    is_new = (i > 950) or (i % 9 == 0)

    emoji = EMOJI_BY_CATEGORY.get(category, "📦")

    return {
        "id": i,
        "name": f"{base_name} #{i}",
        "price": price,
        "variant": f"{variant_suffix} · {category}",
        "image_emoji": emoji,
        "is_hot": is_hot,
        "is_new": is_new,
        "rating": rating,
        "reviews": reviews,
    }

products = [make_product(i) for i in range(1, 1001)]

