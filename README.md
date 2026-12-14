# AI WhatsApp Support Bot

An AI-powered customer support system that automatically handles customer queries through **WhatsApp** and **redirects phone calls to the chatbot**.
The system uses **Retrieval-Augmented Generation (RAG)** with company knowledge to provide accurate answers and reduce the need for human support agents.

---

# Project Motivation

Many businesses struggle with handling large volumes of customer calls and repetitive support queries. Traditional call centers are expensive and inefficient for common questions like:

* Pricing information
* Refund policies
* Service details
* FAQs

This project aims to solve that problem by:

1. Redirecting incoming phone calls to a **WhatsApp AI chatbot**
2. Using company documents as the knowledge base
3. Providing instant automated responses through **AI + RAG**

The system allows businesses to automate support while still giving customers a convenient messaging interface.

---

# Key Features

### AI Customer Support

The chatbot answers customer questions using company knowledge documents.

### Retrieval-Augmented Generation (RAG)

Instead of hallucinating answers, the AI retrieves relevant information from the company's knowledge base.

### WhatsApp Chatbot Integration

Customers interact with the support bot through **WhatsApp using Twilio's API**.

### Call → WhatsApp Redirect

If a customer calls the support number:

1. The call automatically hangs up
2. The user receives a WhatsApp message
3. The AI chatbot continues the conversation

This reduces call center load significantly.

### Conversation Memory

The chatbot remembers recent messages to maintain context during a conversation.

### Modular Architecture

The project supports multiple messaging and AI providers.

---

# System Architecture

Customer Interaction Flow

Phone Call / WhatsApp
↓
Twilio API
↓
FastAPI Backend
↓
RAG Retriever (Vector Database)
↓
Groq LLM
↓
AI Generated Response
↓
WhatsApp Message Sent to Customer

---

# Tech Stack

Backend

* FastAPI

AI Model

* Groq (LLaMA 3.3 70B)

Retrieval System

* ChromaDB Vector Database
* LangChain Retrieval

Messaging

* Twilio WhatsApp API
* Twilio Voice API

Infrastructure

* Docker (for deployment)
* Render (planned deployment)

---

# Project Structure

```
app/
 ├ routes/
 │   ├ chatbot.py
 │   ├ whatsapp.py
 │   ├ twilio.py
 │   └ calls.py
 │
 ├ services/
 │   ├ providers/
 │   │   ├ twilio_service.py
 │   │   └ whatsapp_service.py
 │   │
 │   └ ai_service.py
 │
 ├ rag/
 │   ├ ingest.py
 │   ├ loader.py
 │   └ retriever.py
 │
 ├ database/
 │   └ memory.py
 │
 ├ config.py
 └ main.py

company_data/
vector_db/

requirements.txt
Dockerfile
README.md
.env
```

---

# How the AI Works

### Step 1: User Sends Message

Customer sends a message through WhatsApp.

### Step 2: Webhook Trigger

Twilio forwards the message to the FastAPI webhook.

### Step 3: Context Retrieval

The system searches the vector database for relevant company documents.

### Step 4: AI Response Generation

Groq LLM generates a response using the retrieved context.

### Step 5: Message Sent Back

Twilio sends the AI response back to the customer on WhatsApp.

---

# Call Redirect Workflow

When a user calls the support number:

1. Twilio Voice receives the call
2. FastAPI webhook is triggered
3. The call is automatically hung up
4. A WhatsApp message is sent to the caller
5. The AI chatbot continues the support conversation

This allows businesses to shift support from calls to messaging.

---

# Steps Completed So Far

```
Step 1  FastAPI backend              Completed
Step 2  Groq AI integration          Completed
Step 3  Basic RAG system             Completed
Step 4  Vector RAG with ChromaDB     Completed
Step 5  WhatsApp chatbot integration Completed
Step 6  Call redirect system         Completed
Step 7  Deployable template          In Progress
```

---

# Current Capabilities

* AI answers customer queries from company knowledge
* WhatsApp chatbot support
* Automatic call redirect to WhatsApp
* Context-aware responses with memory
* Vector search using ChromaDB

---

# Future Improvements

* Admin dashboard for uploading company documents
* Multi-company SaaS support
* Conversation analytics
* Customer intent classification
* Deployment on cloud infrastructure

---

# Running the Project Locally

Install dependencies

```
pip install -r requirements.txt
```

Run the server

```
uvicorn app.main:app --reload
```

Expose webhook using ngrok

```
ngrok http 8000
```

Configure Twilio webhooks using the public ngrok URL.

---

# Deployment

The project will be deployed using:

* Docker
* Render cloud platform

Once deployed, the webhook endpoints will be publicly accessible without ngrok.

---

# Author

Kishan Kumar
Computer Science Student
AI / Backend Developer

---

# License

MIT License
