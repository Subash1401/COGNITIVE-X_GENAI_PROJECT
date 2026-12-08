import chromadb
from core.config import CHROMA_PATH, COLLECTION_NAME
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME, metadata={"hnsw:space":"cosine"})

def add_chunks(records):
    if not records: return
    collection.upsert(ids=[r['id'] for r in records], documents=[r['text'] for r in records], embeddings=[r['embedding'] for r in records], metadatas=[r['metadata'] for r in records])

def vector_search(query_embedding, top_k=10):
    if collection.count() == 0: return []
    res = collection.query(query_embeddings=[query_embedding], n_results=min(top_k, collection.count()))
    rows=[]
    for i, doc in enumerate(res.get('documents',[[]])[0]):
        rows.append({'text':doc, 'metadata':res['metadatas'][0][i], 'distance':res['distances'][0][i], 'id':res['ids'][0][i]})
    return rows

def all_records():
    if collection.count()==0:return []
    data=collection.get(include=['documents','metadatas','embeddings'])
    rows=[]
    for i,doc in enumerate(data['documents']):
        rows.append({'id':data['ids'][i], 'text':doc, 'metadata':data['metadatas'][i], 'embedding':data['embeddings'][i]})
    return rows

def delete_file(filename):
    if collection.count():
        data=collection.get(where={'filename':filename})
        if data['ids']: collection.delete(ids=data['ids'])
