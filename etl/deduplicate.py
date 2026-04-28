def remove_duplicates(products):
    seen = set()
    unique = []
    for p in products:
        key = (p['product_id'], p['retailer'])
        if key not in seen:
            seen.add(key)
            unique.append(p)
    return unique
