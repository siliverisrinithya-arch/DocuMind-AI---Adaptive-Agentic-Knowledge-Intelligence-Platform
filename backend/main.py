import os
import json
from dotenv import load_dotenv
from groq import Groq
import uuid
import random
import re
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypdf import PdfReader

from rag_engine import add_document, search_documents
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY is missing. Check your .env file.")


groq_client = Groq(api_key=groq_api_key)

# --------------------------------------------------
# APPLICATION INITIALIZATION
# --------------------------------------------------

app = FastAPI(
    title="DocuMind AI",
    description="Agentic RAG-Based Intelligent Learning and Assessment Platform",
    version="1.1.0"
)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# STORAGE
# --------------------------------------------------

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Stores generated quizzes during the current server session.
quiz_store = {}


# --------------------------------------------------
# REQUEST MODELS
# --------------------------------------------------

class QuestionRequest(BaseModel):
    document_id: str
    question: str


class QuizRequest(BaseModel):
    document_id: str
    num_questions: int = 5
    difficulty: str = "medium"


class QuizSubmission(BaseModel):
    quiz_id: str
    answers: dict[str, int]


# --------------------------------------------------
# HOME ENDPOINT
# --------------------------------------------------

@app.get("/")
async def home():

    return {
        "message": "Welcome to DocuMind AI",
        "description": "Intelligent PDF Learning and Assessment Platform",
        "features": [
            "PDF Upload",
            "Document Indexing",
            "RAG Question Answering",
            "Source Citations",
            "Quiz Generation",
            "Automatic Quiz Evaluation",
            "Performance Analytics"
        ],
        "status": "Running"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "application": "DocuMind AI"
    }


# --------------------------------------------------
# PDF UPLOAD AND PROCESSING
# --------------------------------------------------

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    document_id = str(uuid.uuid4())

    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    try:

        file_content = await file.read()

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        with open(file_path, "wb") as pdf_file:
            pdf_file.write(file_content)

        reader = PdfReader(str(file_path))

        if reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Encrypted PDFs are not supported."
            )

        extracted_pages = []

        total_characters = 0

        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text() or ""

            total_characters += len(page_text)

            extracted_pages.append({
                "page": page_number,
                "text": page_text
            })

        if total_characters == 0:
            raise HTTPException(
                status_code=400,
                detail="No extractable text found. The PDF may be scanned."
            )

        indexing_result = add_document(
            document_id=document_id,
            filename=file.filename,
            extracted_pages=extracted_pages
        )

        return {
            "message": "PDF uploaded and indexed successfully",
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(reader.pages),
            "total_characters": total_characters,
            "total_chunks": indexing_result["total_chunks"],
            "vocabulary_size": indexing_result["vocabulary_size"],
            "status": "Ready for questions and quiz generation"
        }

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except Exception as error:

        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )


# --------------------------------------------------
# RAG QUESTION ANSWERING
# --------------------------------------------------

@app.post("/ask")
async def ask_question(request: QuestionRequest):

    try:

        if not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Please enter a question."
            )

        results = search_documents(
            document_id=request.document_id,
            query=request.question,
            top_k=5
        )

        if not results:

            return {
                "question": request.question,
                "answer": "I could not find relevant information in the uploaded PDF.",
                "sources": [],
                "status": "Insufficient evidence"
            }

        context = []

        sources = []

        for result in results:

            context.append(result["text"])

            sources.append({
                "filename": result["filename"],
                "page": result["page"],
                "similarity_score": round(
                    result["similarity_score"], 4
                ),
                "text": result["text"]
            })

        return {
            "question": request.question,
            "answer": (
                "The following relevant information was retrieved "
                "from your uploaded document. Review the passages "
                "and page references below."
            ),
            "retrieved_context": context,
            "sources": sources,
            "status": "Retrieval successful"
        }

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {str(error)}"
        )


# --------------------------------------------------
# ADVANCED AI-POWERED QUIZ GENERATION
# --------------------------------------------------

@app.post("/generate-quiz")
async def generate_quiz(request: QuizRequest):

    try:

        if request.num_questions < 1 or request.num_questions > 20:
            raise HTTPException(
                status_code=400,
                detail="Choose between 1 and 20 questions."
            )

        difficulty = request.difficulty.lower()

        if difficulty not in ["easy", "medium", "hard"]:
            raise HTTPException(
                status_code=400,
                detail="Difficulty must be easy, medium, or hard."
            )

        # Retrieve relevant PDF content.

        results = search_documents(
            document_id=request.document_id,
            query="important concepts definitions explanations examples",
            top_k=20
        )

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No relevant content found."
            )

        # Prepare PDF context with source pages.

        context_parts = []

        for result in results:
            context_parts.append(
                f"PAGE {result['page']}:\n{result['text']}"
            )

        # Randomize retrieved context
        random.shuffle(context_parts)

        context = "\n\n".join(context_parts)

        # Generate questions using Groq AI
        prompt = f"""
You are an expert educational assessment generator.

Generate exactly {request.num_questions} unique multiple-choice
questions using ONLY the supplied PDF content.

Difficulty: {difficulty}

Requirements:

1. Test conceptual understanding.
2. Generate different questions.
3. Provide exactly four options per question.
4. Include one correct answer and three plausible distractors.
5. Never use unrelated paragraphs as options.
6. Do not invent information.
7. Explain why the correct answer is correct.
8. Include the original PDF page number.
9. Include a mixture of conceptual, analytical,
   application-based and scenario-based questions.

10. Avoid repeatedly testing the same concept.

11. Use different question structures and wording
    across quiz generations.

12. For hard difficulty, require deeper reasoning
    and practical application.

13. Make all four options meaningful and relevant
    to the question.

14. Avoid simple definition-only questions when
    the document supports deeper assessment.

Return ONLY valid JSON:

{{
    "questions": [
        {{
            "question": "Write a conceptual question",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "correct_answer": 0,
            "explanation": "Explanation of the correct answer",
            "source_page": 1
        }}
    ]
}}

correct_answer must be an integer between 0 and 3.

PDF CONTENT:

{context}
"""

        response = groq_client.chat.completions.create(

            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "Generate accurate educational MCQs grounded in the supplied PDF."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.75,
            response_format={"type": "json_object"}

        )

        generated_data = json.loads(
            response.choices[0].message.content
        )

        generated_questions = generated_data.get("questions", [])

        if len(generated_questions) != request.num_questions:
            raise ValueError(
                "AI generated an incorrect number of questions. Please retry."
            )

        questions = []

        correct_answers = {}

        explanations = {}

        valid_pages = {
            result["page"] for result in results
        }

        for index, item in enumerate(generated_questions):

            options = item.get("options", [])

            correct_option = item.get("correct_answer")

            source_page = item.get("source_page")

            if len(options) != 4:
                raise ValueError("Each question must have four options.")

            if (
                not isinstance(correct_option, int)
                or isinstance(correct_option, bool)
                or correct_option not in range(4)
            ):
                raise ValueError("Invalid correct answer generated.")

            if source_page not in valid_pages:
                raise ValueError("Invalid source page generated.")

            question_id = index + 1

            correct_answers[str(question_id)] = correct_option

            explanations[str(question_id)] = item.get(
                "explanation",
                "The answer is supported by the uploaded document."
            )

            questions.append({

                "question_id": question_id,

                "question": item["question"],

                "options": options,

                "source": {
                    "page": source_page
                }

            })

        quiz_id = str(uuid.uuid4())

        quiz_store[quiz_id] = {

            "document_id": request.document_id,

            "difficulty": difficulty,

            "questions": questions,

            "correct_answers": correct_answers,

            "explanations": explanations

        }

        return {

            "message": "AI-powered quiz generated successfully",

            "quiz_id": quiz_id,

            "document_id": request.document_id,

            "difficulty": difficulty,

            "total_questions": len(questions),

            "questions": questions,

            "status": "Quiz ready"

        }

    except HTTPException:
        raise

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Quiz generation failed: {str(error)}"
        )
# --------------------------------------------------
# QUIZ SUBMISSION AND AUTOMATIC EVALUATION
# --------------------------------------------------

@app.post("/submit-quiz")
async def submit_quiz(submission: QuizSubmission):

    try:

        quiz = quiz_store.get(submission.quiz_id)

        if not quiz:
            raise HTTPException(
                status_code=404,
                detail="Quiz not found. Generate a new quiz."
            )

        correct_answers = quiz["correct_answers"]

        questions = quiz["questions"]

        total_questions = len(correct_answers)

        score = 0

        feedback = []

        weak_pages = []

        for question in questions:

            question_id = str(question["question_id"])

            correct_option = correct_answers[question_id]

            selected_option = submission.answers.get(question_id)

            is_correct = selected_option == correct_option

            if is_correct:
                score += 1

            else:
                weak_pages.append(question["source"]["page"])

            feedback.append({

                "question_id": int(question_id),

                "question": question["question"],

                "selected_answer": (
                    question["options"][selected_option]
                    if selected_option is not None
                    and 0 <= selected_option < len(question["options"])
                    else None
                ),

                "correct_answer": question["options"][correct_option],

                "is_correct": is_correct,

                "explanation": (
                    question["options"][correct_option]
                ),

                "source": question["source"]

            })

        percentage = round(
            (score / total_questions) * 100, 2
        )

        if percentage >= 80:
            performance = "Excellent"

        elif percentage >= 60:
            performance = "Good"

        elif percentage >= 40:
            performance = "Needs Improvement"

        else:
            performance = "More Practice Recommended"

        # Identify pages associated with incorrect answers.

        weak_pages = sorted(set(weak_pages))

        # Prevent accidental resubmission.

        del quiz_store[submission.quiz_id]

        return {

            "message": "Quiz evaluated successfully",

            "quiz_id": submission.quiz_id,

            "total_questions": total_questions,

            "correct_answers": score,

            "incorrect_answers": total_questions - score,

            "score": score,

            "percentage": percentage,

            "performance": performance,

            "weak_pages": weak_pages,

            "feedback": feedback,

            "status": "Evaluation completed"

        }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Quiz evaluation failed: {str(error)}"
        )


# --------------------------------------------------
# API STATUS
# --------------------------------------------------

@app.get("/api/status")
async def api_status():

    return {
        "application": "DocuMind AI",
        "version": "1.1.0",
        "backend": "FastAPI",
        "retrieval": "TF-IDF + Cosine Similarity",
        "quiz_evaluation": "Automatic scoring",
        "status": "Operational"
    }