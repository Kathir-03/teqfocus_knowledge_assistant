import streamlit as st

from services.file_service import save_uploaded_file
from services.parser_service import parse_document
from services.parsed_storage_service import store_parsed_text

st.title("Rag Implemetation")

uploaded_files = st.file_uploader(label="upload the file",type=["pdf","docx","txt","md"],accept_multiple_files=True)

st.divider()

st.subheader("uploaded documents")

if uploaded_files:
    st.success(f"{len(uploaded_files)} documetns uploaded successfully")
    for file in uploaded_files:
        
        try:
            saved_path = save_uploaded_file(file)
            
            extracted_content = parse_document(saved_path)

            parsed_path = store_parsed_text(
                saved_path,
                extracted_content
            )
            
            file_size_kb = file.size/1024
            
            with st.container(border=True):
                col1 , col2 = st.columns([3,1])
                
                with col1:
                    st.write(f"{file.name}")
                    
                with col2:
                    st.write(f"{file_size_kb} kb")
        except Exception as e:
            st.write(e)

else:
    st.write("No documents uploaded")
        
    
