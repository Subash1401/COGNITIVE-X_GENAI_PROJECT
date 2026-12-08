from collections import defaultdict
_sessions=defaultdict(list)

def get_history(session_id):return _sessions[session_id]

def add_message(session_id,role,text):
    _sessions[session_id].append({'role':role,'text':text})
    _sessions[session_id]=_sessions[session_id][-20:]
