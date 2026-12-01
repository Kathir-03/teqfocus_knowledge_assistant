import streamlit as st

import json
from pathlib import Path

from services.file_storage_service import save_uploaded_file
from services.parser_service import parse_document
from services.parsed_storage_service import store_parsed_text
from services.chunk_service import fixed_size_chunk
from services.embedding import embedding
from services.vectordb import store_embeddings
from services.retrival import retrive_chunks

st.title("Rag Implemetation")

uploaded_files = st.file_uploader(label="upload the file",type=["pdf","docx","txt","md"],accept_multiple_files=True)

st.divider()

st.subheader("uploaded documents")

if uploaded_files:
    st.success(f"{len(uploaded_files)} documents uploaded successfully")
    
    for file in uploaded_files:
        
        try:
            saved_path = save_uploaded_file(file) #save uploaded file locally
            
            #display file name in UI
            file_size_kb = file.size/1024
            
            with st.container(border=True):
                col1 , col2 = st.columns([3,1])
                
                with col1:
                    st.write(f"{file.name}")
                    
                with col2:
                    st.write(f"{file_size_kb} kb")
            
            extracted_content = parse_document(saved_path) #parse contents of file
            
            #store parsed content in local storage
            parsed_file_path = store_parsed_text(
                saved_path,
                extracted_content
            )
            
            #chunk parsed contents and dispaly the chunks
            chunked_content = fixed_size_chunk(parsed_file_path,file)
            
            file_name = Path(file.name).stem
            file_path = Path(__file__).resolve().parent / "storage" / "chunks" / f"{file_name}.json"
            
            with open(file_path,"r",encoding="utf-8") as f:
                chunks = json.load(f)
                
            st.header(f"chunks of {file_name}")
            
            for chunk in chunks:
                with st.expander(file_name):
                    st.caption(f"chunk ID: {chunk['chunk_id']}")
                    st.write(chunk["text"]) 
                    
            #embedding
            chunk_embedding = embedding(chunks)
            
            store_embeddings(chunks,chunk_embedding)
                    
            st.divider()
            
        except Exception as e:
            st.write(e)
    
    query = st.text_input("Search",placeholder="Ask something about documents")
    
    if query:
        results = retrive_chunks(query)
        st.subheader("Top 3 relevant chunks")
        
        docs = results["documents"][0]
        metas = results["metadatas"][0]
        distances = results["distances"][0]

        for i, (doc, meta, dist) in enumerate(zip(docs, metas, distances), start=1):
            with st.container(border=True):
                st.markdown(f"**Chunk {i}**")
                st.caption(f"Source: {meta['source']} | Distance: {dist:.3f}")
                st.write(doc)
                
            
else:
    st.write("No documents uploaded")