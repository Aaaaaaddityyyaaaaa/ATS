from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
import base64
from io import BytesIO

load_dotenv()

GEMINI_API_KEY =  os.getenv("GEMINI_API_KEY")

def get_llm() :
  model = ChatGoogleGenerativeAI(model="gemini-1.5-flash" , google_api_key=GEMINI_API_KEY , temperature =1.0 )
  return model


def message(job_desc, images) :
  content = [
        {
            "type": "text",
            "text": f"""
You are an ATS system.

Evaluate the resume against the job description.

JOB DESCRIPTION:
{job_desc}

Return:
- Match %
- Matching skills
- Missing skills
- Strengths
- Weaknesses
- Final recommendation
"""
        }
    ]

    # Add images
  for img in images:
        buffer = BytesIO()
        img.save(buffer , format="PNG")
        img_bytes = buffer.getvalue()
        encoded = base64.b64encode(img_bytes).decode()
        content.append({
            "type": "image_url",
            "image_url":{
                "url": f"data:image/png;base64,{encoded}"
            }
        })
  return HumanMessage(content=content)






