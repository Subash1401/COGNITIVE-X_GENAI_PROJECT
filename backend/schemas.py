from pydantic import BaseModel,Field
class ChatRequest(BaseModel):
    message:str
    session_id:str='default'
    use_documents:bool=True
    history:list=Field(default_factory=list)
class Source(BaseModel):
    filename:str
    page:int|None=None
class ChatResponse(BaseModel):
    answer:str
    sources:list[Source]=Field(default_factory=list)
    query_type:str='GENERAL'
