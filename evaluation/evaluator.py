def _key(item):
    m=item.get('metadata',{})
    return (m.get('filename'),m.get('page'))

def precision_at_k(retrieved,relevant,k):
    if k<=0:return 0.0
    return sum(_key(x) in relevant for x in retrieved[:k])/k

def recall_at_k(retrieved,relevant,k):
    if not relevant:return 0.0
    return sum(_key(x) in relevant for x in retrieved[:k])/len(relevant)

def mrr(retrieved,relevant):
    for rank,item in enumerate(retrieved,1):
        if _key(item) in relevant:return 1/rank
    return 0.0
