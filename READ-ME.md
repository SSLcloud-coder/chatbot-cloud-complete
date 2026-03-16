                +----------------------+
                |        User          |
                |   (Web Browser)      |
                +----------+-----------+
                           |
                           |
                           v
                +----------------------+
                |   Frontend UI        |
                |   HTML + JavaScript  |
                +----------+-----------+
                           |
                           |
                           v
                +----------------------+
                |   FastAPI Backend    |
                |   REST API Server    |
                +----------+-----------+
                           |
                           |
                           v
                +----------------------+
                |   LangChain Engine   |
                |  Document Processing |
                +----------+-----------+
                           |
                           |
                           v
                +----------------------+
                |   Vector Database    |
                |       FAISS          |
                +----------+-----------+
                           |
                           |
                           v
                +----------------------+
                |     PDF Documents    |
                |     Knowledge Base   |
                +----------------------+

                           |
                           v

                +----------------------+
                |   Azure SQL DB       |
                |   Chat History       |
                +----------------------+



 # AI Documentation Chatbot

## Overview

The AI Documentation Chatbot is a web-based application that allows users to ask questions related to PDF documents.
The chatbot processes documents using vector embeddings and retrieves relevant information using semantic search.

## Technologies Used

* Python
* FastAPI
* LangChain
* FAISS Vector Database
* HuggingFace Embeddings
* Azure SQL Database
* Docker
* HTML, CSS, JavaScript

## System Architecture

User → Frontend → FastAPI API → LangChain → FAISS Vector DB → PDF Documents → Azure SQL Database

## Project Structure

CHATBOAT
app
main.py
db.py

docs
PDF files

static
index.html

Dockerfile
requirements.txt

## Features

* AI powered document search
* Semantic similarity search
* Vector database retrieval
* Chat history storage
* Web-based chatbot interface
* Docker container deployment

## Installation

Clone repository

git clone https://github.com/yourusername/ai-document-chatbot.git

Build Docker Image

docker build -t ai-chatbot .

Run Container

docker run -d -p 8000:8000 ai-chatbot

Access Application

http://localhost:8000

## Future Improvements

* ChatGPT-style conversational UI
* Streaming AI responses
* Multi-document indexing
* Cloud deployment
* Authentication and security

## Author

Suresh
DevOps & AI Enthusiast


This project is an AI powered documentation chatbot.

The system allows users to ask questions related to PDF documents. 
The backend is built using FastAPI, which exposes an API endpoint for user queries.

When the application starts, all PDF documents are loaded and processed using LangChain. 
The text from the documents is converted into vector embeddings using a HuggingFace embedding model.

These embeddings are stored in a FAISS vector database which allows fast similarity search.

When a user asks a question, the query is converted into an embedding and compared with stored vectors. 
The most relevant document content is retrieved and returned as the answer.

The frontend is a simple HTML and JavaScript interface that sends requests to the FastAPI backend.

All user queries and responses are stored in an Azure SQL database for logging purposes.

The entire application is containerized using Docker, making it easy to deploy and scale.

This project demonstrates integration of AI, APIs, vector databases, and DevOps containerization.



This project follows a Retrieval-Augmented Generation (RAG) architecture
where document embeddings are stored in a vector database and retrieved
based on semantic similarity.