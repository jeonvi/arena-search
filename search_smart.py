import os
import random
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
import numpy as np

DOCS_DIR = "/Users/vikagukasan/Desktop/project_clear/docs"
VECTORS_PATH = "/Users/vikagukasan/Desktop/project_clear/vectors.npy"

LIMIT = 20000

print("1. Читаем документацию и разбиваем на абзацы...")
all_chunks = []

for root, dirs, files in os.walk(DOCS_DIR):
    for filename in files:
        if not filename.endswith(".html"):
            continue
        path = os.path.join(root, filename)
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            soup = BeautifulSoup(f.read(), "html.parser")

        for tag in soup(["nav", "footer", "header", "script", "style"]):
            tag.decompose()

        title = soup.title.get_text(strip=True) if soup.title else filename

        if any(w in title.lower() for w in ["index", "glossary", "copyright"]):
            continue

        for p in soup.find_all(['p', 'li', 'h1', 'h2', 'h3']):
            text = p.get_text(separator=" ", strip=True)
            if len(text) > 40:
                all_chunks.append({"text": text, "title": title})

print(f"   Найдено абзацев: {len(all_chunks)}")
print(f"   Для умного поиска берём: {LIMIT} абзацев")

random.seed(42)
smart_chunks = random.sample(all_chunks, min(LIMIT, len(all_chunks)))
smart_texts = [c["text"] for c in smart_chunks]

print("2. Загружаем мультиязычную модель...")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

if os.path.exists(VECTORS_PATH):
    print("3. Загружаем готовые векторы...")
    vectors = np.load(VECTORS_PATH)
else:
    print("3. Считаем векторы (один раз, подожди пару минут)...")
    vectors = model.encode(smart_texts, show_progress_bar=True, convert_to_numpy=True)
    np.save(VECTORS_PATH, vectors)
    print("   Векторы сохранены!")

norms = np.linalg.norm(vectors, axis=1)

def search(question, top=5):
    q = model.encode([question], convert_to_numpy=True)[0]
    q_norm = np.linalg.norm(q)
    scores = np.dot(vectors, q) / (norms * q_norm + 1e-9)
    ids = scores.argsort()[-top:][::-1]
    return [smart_chunks[i] for i in ids]