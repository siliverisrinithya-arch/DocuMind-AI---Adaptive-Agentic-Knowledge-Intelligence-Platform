import { useState } from "react";

import {
  LayoutDashboard,
  FileText,
  MessageSquare,
  Brain,
  Settings,
  Upload,
  Send,
  BookOpen,
  CheckCircle,
  Award,
  Sparkles,
  Activity,
  Clock,
  Menu,
  X,
  RefreshCw,
  GraduationCap,
  BarChart3
} from "lucide-react";

import "./App.css";

const API = "http://127.0.0.1:8000";

function App() {

  const [file, setFile] = useState(null);
  const [documentId, setDocumentId] = useState("");

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);

  const [loading, setLoading] = useState(false);

  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [result, setResult] = useState(null);

  const [difficulty, setDifficulty] = useState("medium");
  const [questionCount, setQuestionCount] = useState(5);

  const [activeSection, setActiveSection] = useState("dashboard");
  const [sidebarOpen, setSidebarOpen] = useState(false);


  // PDF UPLOAD

  const uploadPDF = async () => {

    if (!file) {
      alert("Please select a PDF first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {

      setLoading(true);

      const response = await fetch(`${API}/upload-pdf`, {
        method: "POST",
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed");
      }

      setDocumentId(data.document_id);
      setQuiz(null);
      setResult(null);
      setMessages([]);

      alert("PDF uploaded and indexed successfully!");

    } catch (error) {

      alert(error.message);

    } finally {

      setLoading(false);

    }
  };


  // ASK DOCUMENT

  const askQuestion = async () => {

    if (!documentId) {
      alert("Upload a PDF first.");
      return;
    }

    if (!question.trim()) return;

    const userQuestion = question;

    setQuestion("");

    setMessages(prev => [
      ...prev,
      { type: "user", text: userQuestion }
    ]);

    try {

      setLoading(true);

      const response = await fetch(`${API}/ask`, {
        method: "POST",

        headers: {
          "Content-Type": "application/json"
        },

        body: JSON.stringify({
          document_id: documentId,
          question: userQuestion
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Question failed");
      }

      setMessages(prev => [
        ...prev,
        {
          type: "ai",
          text: data.answer || data.response || JSON.stringify(data)
        }
      ]);

    } catch (error) {

      setMessages(prev => [
        ...prev,
        {
          type: "ai",
          text: error.message
        }
      ]);

    } finally {

      setLoading(false);

    }
  };


  // GENERATE QUIZ

  const generateQuiz = async () => {

    if (!documentId) {
      alert("Please upload a PDF first.");
      return;
    }

    try {

      setLoading(true);

      setQuiz(null);
      setResult(null);
      setAnswers({});

      const response = await fetch(`${API}/generate-quiz`, {

        method: "POST",

        headers: {
          "Content-Type": "application/json"
        },

        body: JSON.stringify({

          document_id: documentId,

          num_questions: questionCount,

          difficulty: difficulty

        })

      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Quiz generation failed");
      }

      setQuiz(data);

      setActiveSection("quiz");

    } catch (error) {

      alert(error.message);

    } finally {

      setLoading(false);

    }
  };


  // SUBMIT QUIZ

  const submitQuiz = async () => {

    if (!quiz) return;

    if (Object.keys(answers).length !== quiz.questions.length) {

      alert("Please answer all questions before submitting.");

      return;
    }

    try {

      setLoading(true);

      const response = await fetch(`${API}/submit-quiz`, {

        method: "POST",

        headers: {
          "Content-Type": "application/json"
        },

        body: JSON.stringify({

          quiz_id: quiz.quiz_id,

          answers: answers

        })

      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Quiz submission failed");
      }

      setResult(data);

    } catch (error) {

      alert(error.message);

    } finally {

      setLoading(false);

    }
  };


  // NAVIGATION

  const navigate = (section) => {

    setActiveSection(section);

    setSidebarOpen(false);

    const element = document.getElementById(section);

    if (element) {
      element.scrollIntoView({
        behavior: "smooth",
        block: "start"
      });
    }
  };


  return (

    <div className="app">

      {/* SIDEBAR */}

      <aside className={`sidebar ${sidebarOpen ? "sidebar-open" : ""}`}>

        <div className="brand">

          <div className="brand-icon">
            <Brain size={27} />
          </div>

          <div>
            <h2>DocuMind <span>AI</span></h2>
            <p>Knowledge Intelligence</p>
          </div>

          <button
            className="mobile-close"
            onClick={() => setSidebarOpen(false)}
          >
            <X />
          </button>

        </div>


        <div className="nav-label">
          WORKSPACE
        </div>


        <nav className="navigation">

          <button
            className={activeSection === "dashboard" ? "nav-item active" : "nav-item"}
            onClick={() => navigate("dashboard")}
          >
            <LayoutDashboard size={19} />
            Dashboard
          </button>

          <button
            className={activeSection === "documents" ? "nav-item active" : "nav-item"}
            onClick={() => navigate("documents")}
          >
            <FileText size={19} />
            Documents
          </button>

          <button
            className={activeSection === "assistant" ? "nav-item active" : "nav-item"}
            onClick={() => navigate("assistant")}
          >
            <MessageSquare size={19} />
            AI Assistant
          </button>

          <button
            className={activeSection === "quiz" ? "nav-item active" : "nav-item"}
            onClick={() => navigate("quiz")}
          >
            <BookOpen size={19} />
            Quiz Center
          </button>

          <button
            className={activeSection === "analytics" ? "nav-item active" : "nav-item"}
            onClick={() => navigate("analytics")}
          >
            <BarChart3 size={19} />
            Analytics
          </button>

        </nav>


        <div className="sidebar-bottom">

          <div className="sidebar-help">

            <Sparkles size={22} />

            <h4>AI Learning Space</h4>

            <p>
              Learn smarter with your documents.
            </p>

          </div>

          <div className="profile">

            <div className="profile-avatar">
              S
            </div>

            <div>
              <h4>Student Workspace</h4>
              <p>Personal Account</p>
            </div>

            <Settings size={18} />

          </div>

        </div>

      </aside>


      {/* MAIN CONTENT */}

      <main className="main">


        {/* TOP HEADER */}

        <header className="topbar">

          <button
            className="mobile-menu"
            onClick={() => setSidebarOpen(true)}
          >
            <Menu />
          </button>

          <div className="breadcrumb">
            Workspace <span>/</span> Dashboard
          </div>

          <div className="topbar-right">

            <div className="system-status">
              <span></span>
              System Operational
            </div>

            <div className="top-avatar">
              S
            </div>

          </div>

        </header>


        {/* DASHBOARD */}

        <div className="content">


          <section id="dashboard" className="welcome-section">

            <div>

              <div className="eyebrow">
                <Sparkles size={15} />
                INTELLIGENT LEARNING PLATFORM
              </div>

              <h1>
                Welcome to <span>DocuMind AI</span>
              </h1>

              <p>
                Transform your documents into knowledge.
                Ask questions, explore concepts and test your understanding.
              </p>

            </div>

            <div className="welcome-illustration">
              <Brain size={65} />
            </div>

          </section>


          {/* STATISTICS */}

          <section className="stats-grid">

            <div className="stat-card">

              <div className="stat-icon blue">
                <FileText />
              </div>

              <div>
                <p>Total Documents</p>
                <h2>{documentId ? 1 : 0}</h2>
                <span>Uploaded documents</span>
              </div>

            </div>


            <div className="stat-card">

              <div className="stat-icon green">
                <MessageSquare />
              </div>

              <div>
                <p>Questions Asked</p>

                <h2>
                  {messages.filter(m => m.type === "user").length}
                </h2>

                <span>AI interactions</span>
              </div>

            </div>


            <div className="stat-card">

              <div className="stat-icon purple">
                <Brain />
              </div>

              <div>
                <p>Quiz Questions</p>

                <h2>
                  {quiz ? quiz.total_questions : 0}
                </h2>

                <span>Current assessment</span>
              </div>

            </div>


            <div className="stat-card">

              <div className="stat-icon orange">
                <Award />
              </div>

              <div>
                <p>Latest Score</p>

                <h2>
                  {result ? `${result.percentage}%` : "--"}
                </h2>

                <span>Assessment performance</span>
              </div>

            </div>

          </section>


          {/* DOCUMENT UPLOAD */}

          <section id="documents" className="panel upload-panel">

            <div className="section-heading">

              <div className="heading-icon">
                <Upload />
              </div>

              <div>
                <h2>Document Intelligence</h2>

                <p>
                  Upload your PDF and let AI understand its content.
                </p>
              </div>

            </div>


            <div className="upload-box">

              <div className="upload-icon">
                <Upload size={32} />
              </div>

              <h3>
                Upload your learning document
              </h3>

              <p>
                Select a PDF file to start intelligent document processing.
              </p>

              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={e => setFile(e.target.files[0])}
              />

              {file && (

                <div className="selected-file">
                  <FileText size={18} />
                  {file.name}
                </div>

              )}

              <button
                className="primary-button"
                onClick={uploadPDF}
                disabled={loading}
              >

                <Upload size={18} />

                {loading ? "Processing Document..." : "Upload & Index Document"}

              </button>

            </div>


            {documentId && (

              <div className="document-success">

                <CheckCircle size={19} />

                <div>
                  <strong>Document indexed successfully</strong>

                  <p>
                    Your PDF is ready for AI-powered learning.
                  </p>
                </div>

                <span className="ready-badge">
                  READY
                </span>

              </div>

            )}

          </section>


          {/* AI ASSISTANT */}

          <section id="assistant" className="panel assistant-panel">

            <div className="section-heading">

              <div className="heading-icon green-heading">
                <MessageSquare />
              </div>

              <div>
                <h2>AI Document Assistant</h2>

                <p>
                  Ask questions and explore information from your PDF.
                </p>
              </div>

            </div>


            <div className="chat-window">

              {messages.length === 0 && (

                <div className="chat-empty">

                  <div className="chat-empty-icon">
                    <Brain size={35} />
                  </div>

                  <h3>How can I help you learn?</h3>

                  <p>
                    Ask a question about your uploaded document.
                  </p>

                </div>

              )}


              {messages.map((message, index) => (

                <div
                  key={index}
                  className={`chat-message ${message.type}`}
                >

                  <div className="chat-message-avatar">
                    {message.type === "user" ? "S" : <Brain size={18} />}
                  </div>

                  <div className="chat-message-content">

                    <strong>
                      {message.type === "user" ? "You" : "DocuMind AI"}
                    </strong>

                    <p>{message.text}</p>

                  </div>

                </div>

              ))}

            </div>


            <div className="chat-input-area">

              <input
                value={question}
                onChange={e => setQuestion(e.target.value)}
                onKeyDown={e => {
                  if (e.key === "Enter") askQuestion();
                }}
                placeholder="Ask anything about your document..."
              />

              <button
                className="primary-button"
                onClick={askQuestion}
                disabled={loading}
              >

                <Send size={17} />

                Send

              </button>

            </div>

          </section>


          {/* QUIZ CENTER */}

          <section id="quiz" className="panel quiz-panel">

            <div className="section-heading">

              <div className="heading-icon purple-heading">
                <GraduationCap />
              </div>

              <div>
                <h2>AI Quiz Center</h2>

                <p>
                  Generate personalized assessments from your uploaded PDF.
                </p>
              </div>

            </div>


            <div className="quiz-settings">

              <div className="setting-field">

                <label>Difficulty Level</label>

                <select
                  value={difficulty}
                  onChange={e => setDifficulty(e.target.value)}
                >

                  <option value="easy">Easy</option>

                  <option value="medium">Medium</option>

                  <option value="hard">Hard</option>

                </select>

              </div>


              <div className="setting-field">

                <label>Number of Questions</label>

                <select
                  value={questionCount}
                  onChange={e => setQuestionCount(Number(e.target.value))}
                >

                  <option value="5">5 Questions</option>

                  <option value="10">10 Questions</option>

                  <option value="15">15 Questions</option>

                  <option value="20">20 Questions</option>

                </select>

              </div>


              <button
                className="primary-button generate-button"
                onClick={generateQuiz}
                disabled={loading}
              >

                <Sparkles size={19} />

                {loading ? "Generating Quiz..." : "Generate AI Quiz"}

              </button>

            </div>


            {quiz && (

              <div className="quiz-area">

                <div className="quiz-header">

                  <div>
                    <span className="quiz-label">
                      AI GENERATED ASSESSMENT
                    </span>

                    <h3>Knowledge Assessment</h3>

                    <p>
                      Answer all questions to evaluate your understanding.
                    </p>
                  </div>

                  <div className="quiz-info">

                    <span>{quiz.difficulty}</span>

                    <span>{quiz.total_questions} Questions</span>

                  </div>

                </div>


                {quiz.questions.map((q, index) => (

                  <div
                    className="quiz-question"
                    key={q.question_id}
                  >

                    <div className="question-number">
                      QUESTION {index + 1}
                    </div>

                    <h4>{q.question}</h4>


                    <div className="options-list">

                      {q.options.map((option, optionIndex) => (

                        <label
                          key={optionIndex}
                          className={
                            answers[String(q.question_id)] === optionIndex
                              ? "quiz-option selected"
                              : "quiz-option"
                          }
                        >

                          <input
                            type="radio"
                            name={`question-${q.question_id}`}
                            checked={
                              answers[String(q.question_id)] === optionIndex
                            }
                            onChange={() =>
                              setAnswers(prev => ({
                                ...prev,
                                [String(q.question_id)]: optionIndex
                              }))
                            }
                          />

                          <span className="option-letter">
                            {String.fromCharCode(65 + optionIndex)}
                          </span>

                          {option}

                        </label>

                      ))}

                    </div>

                  </div>

                ))}


                <div className="quiz-footer">

                  <span>
                    {Object.keys(answers).length} of {quiz.questions.length} answered
                  </span>

                  <button
                    className="primary-button"
                    onClick={submitQuiz}
                    disabled={loading}
                  >

                    <CheckCircle size={18} />

                    {loading ? "Evaluating..." : "Submit Assessment"}

                  </button>

                </div>

              </div>

            )}


            {/* RESULTS */}

            {result && (

              <div className="result-area">

                <div className="result-top">

                  <div className="result-icon">
                    <Award size={35} />
                  </div>

                  <h2>Assessment Completed!</h2>

                  <p>Your learning performance has been evaluated.</p>

                  <div className="result-score">
                    {result.percentage}%
                  </div>

                  <h3>
                    {result.score} / {result.total_questions} Correct
                  </h3>

                  <span className="performance-badge">
                    {result.performance}
                  </span>

                </div>


                <div className="result-summary">

                  <div>
                    <CheckCircle />
                    <strong>{result.correct_answers}</strong>
                    <span>Correct</span>
                  </div>

                  <div>
                    <Activity />
                    <strong>{result.incorrect_answers}</strong>
                    <span>Incorrect</span>
                  </div>

                </div>


                <h3 className="feedback-heading">
                  Detailed Answer Analysis
                </h3>


                {result.feedback?.map((item, index) => (

                  <div
                    key={index}
                    className={`feedback-card ${item.is_correct ? "correct" : "incorrect"}`}
                  >

                    <h4>
                      Question {item.question_id}
                    </h4>

                    <p>
                      {item.question}
                    </p>

                    <strong>
                      {item.is_correct ? "✓ Correct" : "✕ Incorrect"}
                    </strong>

                    <p>
                      Your answer: {item.selected_answer || "Not answered"}
                    </p>

                    <p>
                      Correct answer: {item.correct_answer}
                    </p>

                    <div className="explanation">
                      <strong>AI Explanation</strong>

                      <p>{item.explanation}</p>

                      <span>
                        Source: PDF Page {item.source?.page}
                      </span>
                    </div>

                  </div>

                ))}


                <button
                  className="primary-button"
                  onClick={generateQuiz}
                  disabled={loading}
                >

                  <RefreshCw size={18} />

                  Generate Another Quiz

                </button>

              </div>

            )}

          </section>


          {/* ANALYTICS */}

          <section id="analytics" className="panel analytics-panel">

            <div className="section-heading">

              <div className="heading-icon orange-heading">
                <BarChart3 />
              </div>

              <div>
                <h2>Learning Overview</h2>

                <p>
                  Summary of your current learning session.
                </p>
              </div>

            </div>


            <div className="analytics-grid">

              <div className="analytics-card">

                <Activity />

                <h3>Document Status</h3>

                <strong>
                  {documentId ? "Indexed" : "Not Uploaded"}
                </strong>

              </div>


              <div className="analytics-card">

                <MessageSquare />

                <h3>Questions Explored</h3>

                <strong>
                  {messages.filter(m => m.type === "user").length}
                </strong>

              </div>


              <div className="analytics-card">

                <Award />

                <h3>Assessment Score</h3>

                <strong>
                  {result ? `${result.percentage}%` : "Not Available"}
                </strong>

              </div>


              <div className="analytics-card">

                <Clock />

                <h3>Learning Status</h3>

                <strong>
                  {documentId ? "Active" : "Waiting"}
                </strong>

              </div>

            </div>

          </section>


          {/* FOOTER */}

          <footer className="footer">

            <div>
              <Brain size={18} />
              <strong>DocuMind AI</strong>
            </div>

            <p>
              Adaptive Agentic Knowledge Intelligence Platform
            </p>

            <span>
              Powered by AI
            </span>

          </footer>


        </div>

      </main>

    </div>

  );

}

export default App;