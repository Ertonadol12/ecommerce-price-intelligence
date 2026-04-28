class DeltaEncoder:
    @staticmethod
    def encode(price_history):
        deltas = []
        last = None
        for r in price_history:
            if last is not None:
                deltas.append({'date': r['date'], 'delta': r['price'] - last})
            last = r['price']
        return deltas
