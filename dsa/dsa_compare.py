import time
from parse_sms import parse_sms

transactions = parse_sms()
transactions_dict = {t['id']: t for t in transactions}

def linear_search(tx_id):
    for tx in transactions:
        if tx['id'] == tx_id:
            return tx
    return None

search_ids = [t['id'] for t in transactions[:20]]

start = time.time()
for tx_id in search_ids:
    linear_search(tx_id)
end = time.time()
linear_time = end - start

start = time.time()
for tx_id in search_ids:
    transactions_dict.get(tx_id)
end = time.time()
dict_time = end - start

print(f"Linear Search Time: {linear_time:.6f}s")
print(f"Dictionary Lookup Time: {dict_time:.6f}s")