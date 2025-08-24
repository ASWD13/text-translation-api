from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
import os 
from dotenv import load_dotenv
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(model = "openai/gpt-oss-20b",groq_api_key=groq_api_key)

# creating prompt template

system_template = "Translate the following into {language}:"
prompt = ChatPromptTemplate.from_messages([
    ("system", system_template), 
    ("user", "{text}")
 ])
 
parser = StrOutputParser()

 # creating the chain

chain = prompt | model | parser

# app definition
app = FastAPI(title = "Translator API", description = "An API that translates text from one language to another using langchain", version = "1.0.0")

## adding chain routes
add_routes(
    app,
    chain,
    path= "/chain"
 )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

