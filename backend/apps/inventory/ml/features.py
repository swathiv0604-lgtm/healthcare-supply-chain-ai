from datetime import date

def build_features(item):
    return [
        (item.expiry_date - date.today()).days,
        item.quantity,
        item.minimum_quantity,
    ]
