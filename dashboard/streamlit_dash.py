import streamlit as st
import requests

form = st.form(key="key")

with form :
  job_desc = st.text_input(label="Job Description" , placeholder="Enter Description")
  uploaded_file =st.file_uploader(label="upload file" ,type="pdf")
  submit = st.form_submit_button("Analyze")

if submit :
  if not job_desc :
    st.warning("Enter JD")
  elif uploaded_file is None :
    st.warning("Upload Resume")
  else :
    with st.spinner("Analyzing...") :
      pdf_bytes = uploaded_file.getvalue()
      response = requests.post( "http://127.0.0.1:8000/get_score" , data={"job_desc": job_desc},files={ "pdf": ("resume.pdf", pdf_bytes, "application/pdf")})
    if response.status_code == 200:
      result = response.json()
      st.success("Analysis complete ✅")
      st.write(result["answer"])
    else:
      st.error("Something went wrong ❌")




