# 🧠 DocuMind AI
### Adaptive Agentic Knowledge Intelligence Platform

**Transforming static PDF documents into interactive, AI-powered learning experiences using Retrieval-Augmented Generation (RAG) and Large Language Models.**

DocuMind AI is an intelligent document understanding and learning platform that allows users to upload PDF documents, ask questions about their content, generate customized multiple-choice quizzes, and evaluate their knowledge through an interactive dashboard.

The platform combines document processing, hybrid information retrieval, LLM-powered response generation, and automated assessment to make document-based learning smarter and more efficient.

---

## 📌 1. Problem Statement

Students, researchers, and professionals frequently work with lengthy PDF documents containing large amounts of information.

Extracting relevant information, understanding complex topics, preparing questions, and evaluating knowledge manually can be time-consuming.

Traditional question-answering systems may also generate responses without properly grounding them in the user's reference material.

DocuMind AI addresses these challenges by providing an intelligent platform that:

- Understands uploaded PDF documents.
- Retrieves relevant information based on user queries.
- Generates contextual answers using an LLM.
- Automatically creates multiple-choice questions.
- Evaluates quiz submissions and calculates scores.
- Provides an interactive learning experience.

---

## 🎯 2. Project Objectives

The primary objectives are:

1. Build an intelligent PDF-based question-answering system.
2. Implement a Retrieval-Augmented Generation pipeline.
3. Improve document retrieval using hybrid information retrieval.
4. Integrate an LLM for contextual answer generation.
5. Automate quiz creation from uploaded learning materials.
6. Implement automatic answer evaluation and scoring.
7. Develop an interactive frontend for document-based learning.

---

## ✨ 3. Key Features

### 📄 Intelligent PDF Processing
- Upload PDF learning materials.
- Extract textual content from uploaded documents.
- Prepare document content for information retrieval.
- Enable users to interact with their uploaded learning materials.

### 🤖 AI-Powered Document Question Answering
- Ask questions about uploaded PDF documents.
- Retrieve relevant document information.
- Generate context-aware answers using an LLM.
- Ground responses in retrieved document content.

### 🔍 Hybrid Information Retrieval
The platform combines two retrieval approaches:

**TF-IDF (Term Frequency-Inverse Document Frequency)**
- Identifies important terms in documents.
- Measures the relevance of document content to user queries.

**BM25 (Best Matching 25)**
- Uses term-frequency-based ranking.
- Considers document length and term relevance.
- Helps retrieve relevant passages.

Combining these approaches provides a hybrid retrieval mechanism for document-based question answering.

### 📝 AI Quiz Generation
Automatically generate multiple-choice questions from uploaded PDF documents.

Supported configurations:

| Configuration | Options |
|---|---|
| Difficulty | Easy, Medium, Hard |
| Number of questions | 5, 10, 15, 20 |
| Question format | Multiple Choice Questions |
| Content source | Uploaded PDF documents |

### 📊 Automated Quiz Evaluation
- Submit answers through the quiz interface.
- Compare submitted responses against correct answers.
- Calculate quiz scores.
- Display assessment results.

### 🎨 Interactive Learning Dashboard
The React frontend provides a learning workspace with sections for:

- Dashboard
- Documents
- AI Assistant
- Quiz Center
- Analytics
## 📸 4. Application Screenshots

Explore the interactive frontend of DocuMind AI and its key functionalities.

### 🏠 1. Main Dashboard

The dashboard provides a centralized workspace to access document management, AI assistance, quiz generation, and learning analytics.

![DocuMind AI Dashboard]<img width="1917" height="911" alt="image" src="https://github.com/user-attachments/assets/ff23de20-4983-452d-9937-179bd587e015" />


### 📄 2. Document Management

Upload and manage PDF documents to interact with their content through the AI-powered learning platform.

![Document Management]<img width="1908" height="913" alt="image" src="https://github.com/user-attachments/assets/edb2e2e4-3987-418f-ad8b-3db0410103c4" />


### 🤖 3. AI Document Assistant

Ask questions about uploaded PDF documents and explore relevant information retrieved from the document.

![AI Document Assistant]<img width="1906" height="920" alt="image" src="https://github.com/user-attachments/assets/ca4475e8-9dc3-4e3b-95e4-86bd7b506a53" />


### 📝 4. AI Quiz Center

Generate document-based multiple-choice questions with different difficulty levels and customizable question counts.

![AI Quiz Center]<img width="1917" height="886" alt="image" src="https://github.com/user-attachments/assets/a4510fb0-6ece-474c-9428-641d0707b99b" />


### 📊 5. Learning Analytics

View quiz performance and assessment results through the interactive analytics interface.

![Learning Analytics]<img width="1917" height="892" alt="image" src="https://github.com/user-attachments/assets/b3cd7572-9767-4c08-9ad5-eeb0d7062186" />
<img width="1910" height="917" alt="image" src="https://github.com/user-attachments/assets/1a9e34ad-3a07-48fc-905d-8b28687d83c3" />



---

---

## 🏗️ 5. System Architecture

```text
                   USER
                     |
                     v
             REACT FRONTEND
                     |
              REST API REQUESTS
                     |
                     v
              FASTAPI BACKEND
                     |
          +----------+-----------+
          |                      |
          v                      v
     PDF UPLOAD              USER QUERY
          |                      |
          v                      v
    TEXT EXTRACTION        QUERY PROCESSING
          |                      |
          v                      v
  DOCUMENT PREPARATION    HYBRID RETRIEVAL
                                 |
                       +---------+---------+
                       |                   |
                       v                   v
                     TF-IDF               BM25
                       |                   |
                       +---------+---------+
                                 |
                                 v
                         RELEVANT CONTEXT
                                 |
                                 v
                            GROQ LLM
                                 |
                     +-----------+-----------+
                     |                       |
                     v                       v
                AI ANSWERS             QUIZ GENERATION
                                             |
                                             v
                                       MCQ QUESTIONS
                                             |
                                             v
                                      USER SUBMISSION
                                             |
                                             v
                                      QUIZ EVALUATION
                                             |
                                             v
                                      SCORE AND RESULTS
                                             |
                                             v
                                      REACT DASHBOARD
```

---

## 🔄 6. How the Application Works

### Step 1: Document Upload
The user uploads a PDF through the React frontend.

The frontend sends the document to the FastAPI backend using the PDF upload endpoint.

### Step 2: Text Extraction
The backend processes the uploaded PDF using PyPDF and extracts its textual content.

The extracted content is prepared for retrieval.

### Step 3: Document Retrieval
When the user asks a question, the system identifies relevant document content using:

- TF-IDF retrieval.
- BM25 retrieval.

The retrieved information is used as context for the language model.

### Step 4: AI Response Generation
The relevant context and user query are passed to the Groq-powered LLM.

The model generates an answer based on the retrieved document information.

### Step 5: Quiz Generation
The user selects the desired difficulty and number of questions.

The system uses document content to generate multiple-choice questions.

### Step 6: Quiz Evaluation
The user submits their answers.

The backend evaluates the responses and calculates the final score.

### Step 7: Results Display
The frontend displays the quiz results and assessment information.

---

## 🛠️ 7. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Frontend | React.js, CSS |
| Backend | FastAPI |
| Language Model | Groq API |
| Retrieval-Augmented Generation | RAG |
| Information Retrieval | TF-IDF, BM25 |
| PDF Processing | PyPDF |
| API Communication | REST APIs |
| Frontend Development | Vite |
| Version Control | Git, GitHub |

---

## 📂 8. Project Structure

```text
DocuMind-AI/
│
├── backend/
│   ├── main.py
│   ├── rag_engine.py
│   ├── requirements.txt
│   └── .gitignore
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

### Important Backend Files

**main.py**
- Defines FastAPI application routes.
- Handles PDF uploads.
- Manages question-answering requests.
- Handles quiz generation.
- Evaluates quiz submissions.
- Connects the backend with the LLM.

**rag_engine.py**
- Implements document retrieval functionality.
- Handles TF-IDF-based retrieval.
- Implements BM25-based retrieval.
- Supports the retrieval process used for contextual answers.

**requirements.txt**
- Contains the Python dependencies required by the backend.

---

## ⚙️ 9. Installation and Setup

### Prerequisites

Install the following:

- Python 3.10 or higher.
- Node.js and npm.
- Git.
- Groq API key.

### Step 1: Clone the Repository

```bash
git clone [https://github.com/siliverisrinithya-arch/DocuMind-AI---Adaptive-Agentic-Knowledge-Intelligence-Platform.git](https://github.com/siliverisrinithya-arch/DocuMind-AI---Adaptive-Agentic-Knowledge-Intelligence-Platform.git)
cd DocuMind-AI---Adaptive-Agentic-Knowledge-Intelligence-Platform
```

### Step 2: Set Up the Backend

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

Create a `.env` file inside the backend directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key.

### Step 4: Start the Backend

Run:

```bash
uvicorn main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

Access the interactive API documentation:

`http://127.0.0.1:8000/docs`

### Step 5: Set Up the Frontend

Open a new terminal.

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will run at:

`http://localhost:5173`

Open the frontend URL in your browser to access DocuMind AI.

---

## 🔌 10. Backend API Endpoints

The application exposes the following REST API endpoints:

| HTTP Method | Endpoint | Functionality |
|---|---|---|
| POST | `/upload-pdf` | Upload and process PDF documents |
| POST | `/ask` | Ask questions about uploaded documents |
| POST | `/generate-quiz` | Generate document-based MCQs |
| POST | `/submit-quiz` | Submit and evaluate quiz answers |
| GET | `/api/status` | Retrieve application status |

Interactive API testing is available through FastAPI Swagger UI at `/docs`.

---

## 🧠 11. Understanding the RAG Pipeline

Retrieval-Augmented Generation combines information retrieval with language generation.

Instead of depending entirely on the language model's pre-trained knowledge, the system first retrieves relevant information from the uploaded document.

The process can be represented as:

```text
User Question
      |
      v
Query Processing
      |
      v
Document Retrieval
      |
      v
Relevant Context
      |
      v
Prompt Construction
      |
      v
Large Language Model
      |
      v
Contextual Answer
```

### Why RAG?

- Provides document-specific responses.
- Uses external knowledge supplied by the user.
- Reduces dependence on the model's internal knowledge.
- Makes document-based question answering more useful.
- Can help reduce unsupported answers when retrieval and prompting are implemented correctly.

---

## 💡 12. Use Cases

DocuMind AI can be useful for:

**Education**
- Understanding academic notes.
- Preparing for examinations.
- Generating practice questions.

**Research**
- Exploring academic papers.
- Extracting relevant information from research documents.

**Professional Learning**
- Understanding technical documentation.
- Creating assessments from training materials.

**Knowledge Assessment**
- Generating quizzes from reference documents.
- Evaluating learning progress.

---

## 🔮 13. Future Enhancements

The following improvements are planned for future versions:

- Persistent document and quiz storage using MongoDB.
- Support for multiple PDF documents and document collections.
- OCR integration for scanned PDFs.
- Cross-encoder-based reranking.
- Semantic embedding-based retrieval.
- Support for Excel and additional document formats.
- Large-scale quiz generation.
- Background processing for large PDF files.
- Cloud deployment and scalable document processing.
- Retrieval evaluation using metrics such as Precision@K and Recall@K.

---

## 🔐 14. Security Considerations

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- API keys should never be exposed in frontend code.
- Production deployments should use secure environment-variable configuration.
- Uploaded document access should be protected appropriately.

---

## ⭐ 15. Project Vision

DocuMind AI aims to transform traditional document-based learning into an intelligent, interactive, and personalized knowledge experience.

By combining Retrieval-Augmented Generation, hybrid information retrieval, and automated knowledge assessment, the platform demonstrates how modern AI technologies can make learning from documents more accessible and efficient.

**Built with Python, React, FastAPI, and Generative AI.**
