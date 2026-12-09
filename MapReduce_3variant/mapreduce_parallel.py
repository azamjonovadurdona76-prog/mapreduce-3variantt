import time
from multiprocessing import Pool
from mapreduce_core import split_data, mapper, shuffle_and_sort, reducer

def combiner(mapped_pairs):
    local_agg = {}
    for key, (cnt, price) in mapped_pairs:
        if key not in local_agg:
            local_agg[key] = [0, 0.0]
        local_agg[key][0] += cnt
        local_agg[key][1] += price
    return [(k, tuple(v)) for k, v in local_agg.items()]

def worker_map_combine(chunk):
    raw_mapped = mapper(chunk)
    return combiner(raw_mapped)

def run_simulation(num_chunks=4):
    start_time = time.time()
    chunks = split_data("ecommerce_orders.txt", num_chunks=num_chunks)

    with Pool(processes=num_chunks) as pool:
        combined_results = pool.map(worker_map_combine, chunks)

    transmitted_items = sum(len(res) for res in combined_results)
    shuffled = shuffle_and_sort(combined_results)

    with Pool(processes=num_chunks) as pool:
        final_output = pool.map(reducer, shuffled)

    elapsed = round(time.time() - start_time, 4)
    return transmitted_items, elapsed, final_output

if __name__ == "__main__":
    transmitted, elapsed, results = run_simulation(num_chunks=4)
    print(f"Combiner bilan tarmoqqa uzatilgan juftliklar: {transmitted} ta (100 000 o'rniga)")
    print(f"Kamayish koeffitsienti: {round(100000 / transmitted)} barobar")
    print(f"4 ta tugunda bajarilish vaqti: {elapsed} soniya\n")

    print("--- Davlat va toifa bo'yicha statistika (namuna) ---")
    for k, stats in results[:10]:
        print(f"{k:28s} -> {stats}")

    top_segment = max(results, key=lambda x: x[1]["jami_tushum_USD"])
    print(f"\nEng yuqori jami tushum: {top_segment[0]} -> ${top_segment[1]['jami_tushum_USD']}")

    print("\n--- Bo'laklar soni (num_chunks) bo'yicha vaqt tahlili ---")
    for n in [1, 2, 4, 8]:
        _, t_elapsed, _ = run_simulation(num_chunks=n)
        print(f"num_chunks = {n} -> Bajarilish vaqti: {t_elapsed} soniya")