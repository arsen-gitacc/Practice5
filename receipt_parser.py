import re
import json

def parse_receipt(text: str) -> dict:
    item_pattern = re.compile(
        r"\d+\.\s*\n(.+?)\n([\d,]+)\s*x\s*([\d\s,]+)\n([\d\s,]+)",
        re.MULTILINE
    )

    items = []
    prices = []

    for match in item_pattern.finditer(text):
        name = match.group(1).strip()
        quantity = float(match.group(2).replace(',', '.'))
        price = float(match.group(3).replace(' ', '').replace(',', '.'))
        total = float(match.group(4).replace(' ', '').replace(',', '.'))

        items.append({
            "name": name,
            "quantity": quantity,
            "price": price,
            "total": total
        })
        prices.append(total)

    total_match = re.search(r"ИТОГО:\s*([\d\s,]+)", text)
    grand_total = (
        float(total_match.group(1).replace(' ', '').replace(',', '.'))
        if total_match else sum(prices)
    )

    datetime_match = re.search(
        r"Время:\s*(\d{2}\.\d{2}\.\d{4}\s+\d{2}:\d{2}:\d{2})",
        text
    )
    datetime = datetime_match.group(1) if datetime_match else None

    payment_method = None
    if re.search(r"Банковская карта", text, re.IGNORECASE):
        payment_method = "Банковская карта"
    elif re.search(r"Наличные", text, re.IGNORECASE):
        payment_method = "Наличные"

    return {
        "items": items,
        "prices": prices,
        "total_sum": grand_total,
        "datetime": datetime,
        "payment_method": payment_method
    }

def main():
    with open("raw.txt", encoding="utf-8") as f:
        text = f.read()

    receipt_data = parse_receipt(text)
    print(json.dumps(receipt_data, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()