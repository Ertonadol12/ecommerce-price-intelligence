def normalize_product(raw):
    return {
        'product_id': raw.get('product_id'),
        'retailer': raw.get('retailer'),
        'title': (raw.get('title') or '').strip(),
        'price': float(raw['price']) if raw.get('price') else None,
        'url': raw.get('url')
    }
