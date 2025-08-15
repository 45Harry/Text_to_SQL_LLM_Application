from dotenv import load_dotenv
load_dotenv()

import os 
import streamlit as st
import sqlite3

import google.generativeai as genai

# Configure the Google Generative AI client
genai.configure(api_key= os.getenv("GOOGLE_API_KEY"))


## Function to load Google Gemini Model and provide queries as response

def get_gemini_response(question,prompt):
    model = genai.GenerativeModel('gemini-2.5-pro')
    response = model.generate_content([prompt[0],question])
    return response.text


## Function to retrieve query from the database

def read_sql_query(sql,db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    #conn.commit()
    #conn.close()
    for row in rows:
        print(row)
    return rows


## Define your Prompt

prompt =[ """
You are an expert in conveting English questions to SQL query!
The SQL database has the name STUDENT and has the following columns - NAME,CLASS,
SECTION \n\n For example \nExample 1 - How many entries of records are present?,
the SQL command will be something like this SELECT COUNT (*) FROM STUDENT;
\nExample  - Tell me all the students in Data Science Class?,?,
the SQL command will be something like this SELECT COUNT (*) FROM STUDENT where CLASS ='Data Science';
als the sql code should not have ''' in beginning or end and sql word in output


"""
]


## Setup the Streamlit

st.set_page_config(page_title='I Can Retrieve Any SQL Query')
st.header("Gemini App To REtrieve SQL Data")

question = st.text_input("Input: ",key='input')

submit = st.button('Ask the question')

## If Submit si clicked

if submit:
    response = get_gemini_response(question,prompt)
    print(response)
    response = read_sql_query(response,'students.db')
    st.subheader("The Response is :")
    for row in response:
        print(row)
        st.header(row)


