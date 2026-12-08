def build_context(chunks):
    return '\n\n'.join(f"[Source: {c.get('metadata',{}).get('filename','Unknown')} | Page: {c.get('metadata',{}).get('page','?')}]\n{c['text']}" for c in chunks)

def sources(chunks):
    out=[];seen=set()
    for c in chunks:
        m=c.get('metadata',{});key=(m.get('filename'),m.get('page'))
        if key in seen:continue
        seen.add(key);out.append({'filename':m.get('filename','Unknown'),'page':m.get('page',None)})
    return out
