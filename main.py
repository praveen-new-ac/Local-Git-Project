import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv

load_dotenv(override=True)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("Spelling and Grammer Checker")

prompt_template = PromptTemplate(input_variables=["text"],template="""
    Analyze the following text for spelling and grammer errors. Provide:
    1. Corrected text
    2. List of errors found (if any)
    3. Explanation of corrections

    Text: {text}

    Format your resonse as follows:

    **Corrected Text:**
    {corrected text here}

     **Errors Found:**
     - [error 1]: [explanation]
     - [error 2]: [explanation]
     - ...

     **Explanation:**
     [general explanation of corrections]                                                                                                                                            
                                                                                                                                                                                                                                                                                                                                                             
""")

user_input = st.text_area("Enter your text")

if st.button("Check Text"):
    chain = LLMChain(llm=llm,prompt=prompt_template)
    result = chain.run(text=user_input)
    st.markdown(result)