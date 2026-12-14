from fastapi import FastAPI
from groq import Groq
groq_client=Groq(api_key="")

fastapi_obj=FastAPI()

@fastapi_obj.post("/questionRoute")
def questionRoute__(incoming_payload:dict):

    response=groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role":"user","content":incoming_payload["question"]}] 
    )
    
    print(response.choices[0].message.content)
    return{
        "answer":response.choices[0].message.content
    }



