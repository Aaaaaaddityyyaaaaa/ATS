from src.model import get_llm , message

class Pipeline() :
  def __init__(self):
    self.llm = get_llm()
    self.prompt = ""
  def answer(self , job_dec , images) :
    self.prompt = message(job_dec,images) 
    response = self.llm.invoke([self.prompt])
    response
    return response.content
