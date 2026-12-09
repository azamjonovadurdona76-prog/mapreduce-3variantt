from collections import defaultdict

def split_data(filename, num_chunks=4):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
    chunk_size = len(lines) // num_chunks
    return [lines[i:i + chunk_size] for i in range(0, len(lines), chunk_size)]

def mapper(chunk):
    mapped_pairs = []
    for line in chunk:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) == 4:
            _, category, country, price = parts
            key = f"{country}:{category}"
            value = (1, float(price))
            mapped_pairs.append((key, value))
    return mapped_pairs

def shuffle_and_sort(mapped_lists):
    grouped = defaultdict(list)
    for m_list in mapped_lists:
        for key, value in m_list:
            grouped[key].append(value)
    return sorted(grouped.items(), key=lambda x: x[0])

def reducer(shuffled_item):
    key, values_list = shuffled_item
    total_orders = sum(v[0] for v in values_list)
    total_revenue = sum(v[1] for v in values_list)
    avg_check = round(total_revenue / total_orders, 2)

    return (key, {
        "buyurtmalar_soni": total_orders,
        "jami_tushum_USD": round(total_revenue, 2),
        "ortacha_chek_USD": avg_check
    })