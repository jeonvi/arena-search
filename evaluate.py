import json
from search_smart import search as smart_search, all_chunks
from rank_bm25 import BM25Okapi

with open("/Users/vikagukasan/Desktop/project_clear/eval_questions.json", "r", encoding="utf-8") as f:
    tests = json.load(f)

print("Готовим простой поиск...")
tokenized = [c["text"].lower().split() for c in all_chunks]
bm25 = BM25Okapi(tokenized)

def simple_search(q, top=5):
    scores = bm25.get_scores(q.lower().split())
    ids = scores.argsort()[-top:][::-1]
    return [all_chunks[i] for i in ids]

def calc(search_func, name):
    hits = 0
    for t in tests:
        titles = [r["title"].lower() for r in search_func(t["question"])]
        main_word = t["correct"].lower().split()[0]
        if any(main_word in title for title in titles):
            hits += 1
        else:
            print(f"  [Промах] {name}: '{t['question']}'")
    recall = hits / len(tests) * 100
    print(f"РЕЗУЛЬТАТ {name}: {hits}/{len(tests)} ({recall:.1f}%)")
    return recall

if __name__ == "__main__":
    print("\n--- ОЦЕНКА КАЧЕСТВА (Recall@5) ---")
    s = calc(simple_search, "ПРОСТОЙ ПОИСК (BM25)")
    u = calc(smart_search, "УМНЫЙ ПОИСК (Семантический)")
    print("\n--- ИТОГ ---")
    print(f"Простой: {s:.1f}% | Умный: {u:.1f}% | Улучшение: +{u-s:.1f}%")