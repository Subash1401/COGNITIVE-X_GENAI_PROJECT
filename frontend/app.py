import streamlit as st,requests,uuid,os
from dotenv import load_dotenv
load_dotenv()
API=os.getenv('API_URL','http://127.0.0.1:8000')
st.set_page_config(page_title='COGNITIVE-X',page_icon='🧠',layout='wide')
st.title('🧠 COGNITIVE-X')
st.caption('AI Research & Document Intelligence Assistant')
if 'session_id' not in st.session_state:st.session_state.session_id=str(uuid.uuid4())
if 'history' not in st.session_state:st.session_state.history=[]
with st.sidebar:
    st.header('Knowledge Base')
    files=st.file_uploader('Upload PDF, DOCX or TXT',type=['pdf','docx','txt'],accept_multiple_files=True)
    if st.button('Process uploads',disabled=not files):
        for f in files:
            try:
                r=requests.post(API+'/upload',files={'file':(f.name,f.getvalue())},timeout=240)
                st.write(f.name,r.status_code,r.json())
            except Exception as e:st.error(str(e))
    st.divider()
    st.subheader('Indexed files')
    try:
        docs=requests.get(API+'/documents',timeout=5).json()
        for d in docs:
            st.write('📄',d['filename'])
            if st.button('Delete '+d['filename'],key=d['filename']):
                requests.delete(API+'/documents/'+d['filename']);st.rerun()
    except Exception:st.caption('API not connected')
    use_docs=st.toggle('Use documents',True)
    if st.button('Clear chat'):st.session_state.history=[];st.rerun()
for item in st.session_state.history:
    with st.chat_message(item['role']):st.markdown(item['text'])
message=st.chat_input('Ask anything or query your documents...')
if message:
    st.session_state.history.append({'role':'user','text':message})
    with st.chat_message('user'):st.markdown(message)
    with st.chat_message('assistant'):
        with st.spinner('COGNITIVE-X is thinking...'):
            try:
                history=st.session_state.history[:-1]
                r=requests.post(API+'/chat',json={'message':message,'session_id':st.session_state.session_id,'use_documents':use_docs,'history':history},timeout=240)
                r.raise_for_status();data=r.json();answer=data['answer'];sources=data.get('sources',[])
                st.markdown(answer)
                if sources:
                    st.markdown('#### Sources')
                    for s in sources:st.markdown(f"- **{s['filename']}** — Page {s.get('page','?')}")
                full=answer+('\n\n**Sources:**\n'+ '\n'.join(f"- {s['filename']} — Page {s.get('page','?')}" for s in sources) if sources else '')
                st.session_state.history.append({'role':'assistant','text':full})
            except Exception as e:st.error(f'API error: {e}')
