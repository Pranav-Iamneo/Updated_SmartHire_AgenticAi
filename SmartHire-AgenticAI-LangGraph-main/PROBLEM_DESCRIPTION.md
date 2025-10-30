SMARTHIRE - AGENTIC AI INTERVIEW SYSTEM
COMPREHENSIVE PROBLEM DESCRIPTION DOCUMENT

===============================================================================
SECTION 1: PROBLEM STATEMENT
===============================================================================

PROJECT TITLE: SmartHire - Agentic AI Interview System with LangGraph Architecture

BACKGROUND:
Modern recruitment faces critical challenges in efficiently evaluating candidates.
HR teams spend countless hours reviewing resumes, conducting screenings, generating
interview questions, and evaluating responses. Traditional hiring workflows are
linear, time-consuming, and prone to human bias. Resume screening alone takes
15-30 minutes per candidate.

PROBLEM:
Enterprise HR teams, recruitment agencies, and hiring managers struggle with:

1. Resume Screening Bottleneck: Manual review of hundreds of resumes taking days
2. Inconsistent Evaluation: Different interviewers applying varying standards
3. Experience Level Ambiguity: Difficulty assessing candidate seniority accurately
4. Generic Interview Questions: One-size-fits-all approach lacking personalization
5. Subjective Answer Evaluation: Inconsistent scoring across interviewers
6. Time-Intensive Process: 20-40 hours spent per hire on screening
7. Bias and Fairness Issues: Unconscious bias affecting candidate evaluation
8. Poor Candidate Experience: Long wait times frustrating top talent
9. Scalability Limitations: Unable to handle high-volume hiring
10. Knowledge Silos: Interview expertise trapped in individual interviewers

RESULT: Extended time-to-hire (36 days), high cost-per-hire (4000+ per position),
missed qualified candidates, inconsistent quality, poor experience.

OBJECTIVE:
Design and implement a fully automated AI-powered intelligent hiring system that:

1. Parses resumes automatically from PDF documents with structured extraction
2. Predicts experience levels using ML models trained on hiring data
3. Scores resume quality with ML-based assessment of qualifications
4. Analyzes job fit with AI-powered compatibility assessment
5. Generates personalized questions adapted to candidate experience and requirements
6. Evaluates answers intelligently using semantic similarity and AI assessment
7. Orchestrates multi-agent workflows using LangGraph for specialized execution
8. Provides comprehensive scoring with detailed feedback
9. Ensures consistency and fairness with standardized evaluation
10. Reduces time-to-hire from weeks to hours with automated processes


===============================================================================
SECTION 2: FILE STRUCTURE AND ORGANIZATION
===============================================================================

PROJECT ROOT STRUCTURE:

SmartHire-AgenticAI-LangGraph/
│
├── agents/                             [AI Agent Implementations]
│   ├── __init__.py
│   ├── resume_parser.py               [Resume feature extraction]
│   ├── job_fit_analyzer.py            [Job compatibility analysis]
│   ├── question_generator.py          [Question generation]
│   └── answer_evaluator.py            [Answer evaluation]
│
├── ml/                                 [Machine Learning Module]
│   ├── __init__.py
│   ├── models/                        [Trained ML models]
│   │   ├── experience_features.pkl
│   │   ├── experience_level_encoder.pkl
│   │   ├── experience_level_model.pkl
│   │   ├── resume_score_features.pkl
│   │   ├── resume_score_model.pkl
│   │   └── resume_score_scaler.pkl
│   │
│   └── training/                      [ML Training Scripts]
│       ├── __init__.py
│       ├── train_models.py           [Main training script]
│       ├── predict_experience.py     [Experience prediction node]
│       └── score_resume.py           [Resume scoring node]
│
├── nodes/                              [Workflow Node Implementations]
│   ├── __init__.py
│   ├── parse_resume.py               [Resume parsing node]
│   ├── analyze_job_fit.py            [Job fit analysis node]
│   ├── generate_questions.py         [Question generation node]
│   └── evaluate_answers.py           [Answer evaluation node]
│
├── utils/                              [Utility Functions]
│   ├── __init__.py
│   ├── pdf_extractor.py              [PDF text extraction]
│   └── semantic_search.py            [Semantic similarity]
│
├── data/                               [Data Directory]
│   ├── resume/                       [PDF Resume Files]
│   │   ├── Data Engineer/            [5 candidate resumes]
│   │   ├── Software Developer/       [5 candidate resumes]
│   │   ├── Software Engineer/        [2 candidate resumes]
│   │   └── Test Engineer/            [3 candidate resumes]
│   │
│   ├── job_descriptions.csv          [Job role specifications]
│   ├── experience_level_training_dataset.csv    [Training data]
│   ├── resume_fit_training_dataset.csv          [Training data]
│   ├── resume_score_training_dataset.csv        [Training data]
│   └── sample_resumes.py             [Sample data loader]
│
├── main.py                            [Streamlit Application Interface]
├── state.py                           [State schema definition]
├── graph.py                           [LangGraph Workflow Definition]
├── workflow_runner.py                 [Workflow execution wrapper]
├── installation.txt                   [Python dependencies]
├── .env                               [Environment variables]
├── README.md                          [Setup and usage guide]
├── PROBLEM_STATEMENT.md               [Detailed problem description]
└── SmartHire.pdf                      [Project documentation]


===============================================================================
SECTION 3: CORE MODULES AND THEIR PURPOSES
===============================================================================

MODULE 1: state.py
-------------------
Purpose: Define centralized state schema for candidate evaluation workflow

Location: ./state.py

Class Definition: CandidateState (TypedDict)

State Fields:

  Input Data:
    resume_text (str): Raw text extracted from candidate resume
    job_description (str): Target job description
    job_title (str): Target job role title
    candidate_name (str): Candidate full name

  Extracted Features:
    resume_features (Dict): Structured resume information
    experience_level (str): Predicted experience level
    resume_score (float): Resume quality score
    job_fit (Dict): Job compatibility analysis

  Interview Data:
    questions (List): Generated interview questions
    answers (List): Candidate submitted answers

  Results:
    final_score (float): Final interview score
    feedback (str): Overall feedback

  Control Flow:
    current_step (str): Current workflow step
    errors (List): Error messages during execution

Usage: Passed between agents in workflow, maintains state consistency


MODULE 2: main.py
-----------------
Purpose: Streamlit web application interface for user interaction

Location: ./main.py

Key Functions:

  load_job_data()
    Parameters: None
    Returns: DataFrame with job descriptions
    Purpose: Load job descriptions from CSV

  [Streamlit Components]:
    - Resume upload and selection interface
    - Job role selection
    - AI analysis triggering
    - Interview question display
    - Answer submission form
    - Results and scoreboard display

Key Sections:

  Tab 1 - Resume & Fit Analysis:
    - Designation selection (Data Engineer, Software Developer, etc.)
    - Resume file selection from available PDFs
    - Job role selection from database
    - Job description display with requirements
    - AI analysis trigger button
    - Resume feature display with skills, experience, certifications

  Tab 2 - Interview QA Session:
    - Display AI-generated questions
    - Text input for candidate answers
    - Reference answer display
    - Answer submission button

  Tab 3 - Scoreboard:
    - Overall performance metrics
    - Question-wise detailed feedback
    - Answer evaluation scores
    - Export results as JSON

Configuration:
  RESUME_DIR: "data/resume"
  JOB_DESC_PATH: "data/job_descriptions.csv"


MODULE 3: graph.py
------------------
Purpose: Define LangGraph workflow for multi-agent orchestration

Location: ./graph.py

Functions:

  create_workflow()
    Parameters: None
    Returns: CompiledGraph
    Purpose: Create main resume analysis workflow

    Workflow Sequence:
      1. parse_resume: Extract resume features
      2. predict_experience: Predict experience level
      3. score_resume: Score resume quality
      4. analyze_job_fit: Analyze job compatibility
      5. generate_questions: Generate interview questions
      6. END

    Edge Connections:
      parse_resume -> predict_experience
      predict_experience -> score_resume
      score_resume -> analyze_job_fit
      analyze_job_fit -> generate_questions
      generate_questions -> END

  create_evaluation_workflow()
    Parameters: None
    Returns: CompiledGraph
    Purpose: Create answer evaluation workflow

    Workflow Sequence:
      1. evaluate_answers: Score candidate answers
      2. END

Variables Created:
  app = create_workflow()
  evaluation_app = create_evaluation_workflow()


MODULE 4: nodes/parse_resume.py
--------------------------------
Purpose: Extract structured features from PDF resumes using Gemini AI

Function: parse_resume(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with resume_text

Returns: CandidateState updated with resume_features and candidate_name

Processing Steps:
  1. Extract text from resume (already done before node)
  2. Send to Gemini API with structured extraction prompt
  3. Parse JSON response
  4. Extract features:
     - full_name, email, phone
     - education (degree, major, university, graduation_year)
     - total_experience_years
     - skills (list)
     - projects (list)
     - certifications (list)
     - leadership_experience (boolean)
     - has_research_work (boolean)
     - work_experience (list with details)
  5. Update state with extracted features

Output Format:
  resume_features: {
    "full_name": str,
    "email": str,
    "phone": str,
    "education": {...},
    "total_experience_years": float,
    "skills": [...],
    "projects": [...],
    "certifications": [...],
    "leadership_experience": bool,
    "has_research_work": bool,
    "work_experience": [...]
  }


MODULE 5: ml/training/predict_experience.py
---------------------------------------------
Purpose: Predict candidate experience level using ML model

Function: predict_experience(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with resume_features

Returns: CandidateState updated with experience_level

Processing Steps:
  1. Load trained ML model from models/experience_level_model.pkl
  2. Extract features from resume_features:
     - skills_count: Length of skills list
     - projects_count: Length of projects list
     - certifications_count: Length of certifications list
     - leadership_experience: Boolean converted to binary
     - has_research_work: Boolean converted to binary
  3. Apply ML model for classification
  4. Get prediction probability for confidence scoring
  5. Return experience level with confidence

Experience Levels:
  Junior: 0-2 years experience
  Mid-Level: 2-5 years experience
  Senior: 5+ years experience

Output Format:
  experience_level: str (Junior/Mid-Level/Senior)
  experience_prediction_confidence: float (0-1)


MODULE 6: ml/training/score_resume.py
---------------------------------------
Purpose: Score resume quality on 0-10 scale using ML regression model

Function: predict_resume_score(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with resume_features

Returns: CandidateState updated with resume_score

Processing Steps:
  1. Load trained ML model from models/resume_score_model.pkl
  2. Extract features from resume_features:
     - total_experience_years
     - skills_count
     - projects_count
     - certifications_count
     - education_level (encoded)
  3. Apply ML regression model for score prediction
  4. Scale score to 0-10 range if needed
  5. Calculate component breakdown scores:
     - experience_score (30% weight)
     - skills_score (25% weight)
     - projects_score (20% weight)
     - certifications_score (15% weight)
     - education_score (10% weight)

Output Format:
  resume_score: float (0-10)
  score_breakdown: {...}
  scoring_factors: {...}


MODULE 7: nodes/analyze_job_fit.py
-----------------------------------
Purpose: Analyze job fit using AI-powered compatibility assessment

Function: analyze_job_fit(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with resume_features, job_description,
                         job_title

Returns: CandidateState updated with job_fit analysis

Processing Steps:
  1. Prepare comparison between candidate skills and job requirements
  2. Send to Gemini API with analysis prompt
  3. Parse JSON response containing:
     - fit_score (0-10)
     - job_fit (Excellent/Good/Moderate/Poor)
     - reason (explanation)
     - matching_skills (list)
     - missing_skills (list)
     - experience_alignment (Aligned/Partial/Misaligned)
     - strengths (list)
     - gaps (list)
     - recommendation

Fit Categories:
  Excellent Fit (9-10): 90%+ skill match
  Good Fit (7-8.9): 70-89% skill match
  Moderate Fit (5-6.9): 50-69% skill match
  Poor Fit (0-4.9): Less than 50% match

Output Format:
  job_fit: {
    "fit_score": float,
    "job_fit": str,
    "reason": str,
    "matching_skills": [...],
    "missing_skills": [...],
    "experience_alignment": str,
    "strengths": [...],
    "gaps": [...],
    "recommendation": str
  }


MODULE 8: nodes/generate_questions.py
--------------------------------------
Purpose: Generate personalized interview questions adapted to candidate profile

Function: generate_questions(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with resume_features, experience_level,
                         job_title, job_description

Returns: CandidateState updated with questions list

Processing Steps:
  1. Determine question distribution based on experience_level:
     Junior: 60% concept, 40% coding
     Mid-Level: 40% concept, 40% coding, 20% experience
     Senior: 40% concept, 20% coding, 40% experience

  2. Send to Gemini API with question generation prompt
  3. Generate 5 personalized questions covering:
     - Relevant skills from resume
     - Job requirements
     - Experience-appropriate difficulty

  4. For each question include:
     - question (string)
     - type (concept/coding/experience)
     - difficulty (easy/medium/hard)
     - topic (relevant domain)
     - reference_answer (model answer)
     - evaluation_criteria (list)

Output Format:
  questions: [
    {
      "question": str,
      "type": str,
      "difficulty": str,
      "topic": str,
      "reference_answer": str,
      "evaluation_criteria": [...]
    },
    ...
  ]
  question_distribution: {...}
  total_questions: int


MODULE 9: nodes/evaluate_answers.py
------------------------------------
Purpose: Evaluate candidate answers using semantic similarity and AI assessment

Function: evaluate_answers(state: CandidateState) -> CandidateState

Parameters:
  state (CandidateState): Input state with questions, answers

Returns: CandidateState updated with scores, feedback, final_score

Processing Steps:
  1. For each answer, determine evaluation method based on question type:
     - Concept Questions: Use SBERT semantic similarity
     - Coding Questions: Use Gemini AI assessment
     - Experience Questions: Use Gemini AI assessment

  2. For Concept Questions (SBERT):
     Load sentence-transformers model
     Calculate semantic similarity between reference and candidate answer
     Map similarity to score (0.85+ = 9-10, 0.70-0.84 = 7-8.9, etc.)

  3. For Coding Questions (Gemini AI):
     Evaluate correctness, time complexity, space complexity
     Check edge case handling
     Assess code quality and readability

  4. Generate detailed feedback including:
     - score (0-10)
     - feedback (string)
     - strengths (list)
     - improvements (list)

  5. Calculate final_score as weighted average across all answers

  6. Generate overall_feedback summarizing performance

Output Format:
  answers: [
    {
      "answer": str,
      "score": float,
      "feedback": str,
      "evaluation_method": str,
      "strengths": [...],
      "improvements": [...]
    },
    ...
  ]
  final_score: float
  overall_feedback: str
  score_breakdown: {...}


MODULE 10: ml/training/train_models.py
---------------------------------------
Purpose: Train machine learning models for experience prediction and resume scoring

Functions:

  train_experience_predictor()
    Parameters: None
    Returns: None (saves model to disk)
    Purpose: Train RandomForestClassifier for experience level prediction

    Input Data: experience_level_training_dataset.csv

    Features Used:
      - skills_count
      - projects_count
      - certifications_count
      - leadership_experience
      - has_research_work

    Target: experience_level (Junior/Mid-Level/Senior)

    Output: models/experience_level_model.pkl
    Performance: ~87% test accuracy

  train_resume_scorer()
    Parameters: None
    Returns: None (saves model to disk)
    Purpose: Train RandomForestRegressor for resume quality scoring

    Input Data: resume_score_training_dataset.csv

    Features Used:
      - total_experience_years
      - skills_count
      - projects_count
      - certifications_count
      - education_level

    Target: resume_score (0-10)

    Output: models/resume_score_model.pkl
    Performance: ~0.82 R² score


MODULE 11: utils/pdf_extractor.py
-----------------------------------
Purpose: Extract text from PDF resume files

Function: extract_text_from_pdf(file_path: str) -> str

Parameters:
  file_path (str): Path to PDF file

Returns: Extracted text as string

Processing:
  1. Use PyMuPDF (fitz) library to open PDF
  2. Iterate through all pages
  3. Extract text from each page
  4. Join text from all pages
  5. Handle encoding issues and special characters
  6. Return complete text or error message

Error Handling:
  Returns error message if PDF cannot be read: "[Error extracting text: ...]"


MODULE 12: workflow_runner.py
------------------------------
Purpose: Execute LangGraph workflow with progress tracking and error handling

Function: run_workflow_with_progress(initial_state: CandidateState)
          -> Tuple[dict, Optional[str]]

Parameters:
  initial_state (CandidateState): Initial state with resume_text, job_description,
                                 job_title

Returns: Tuple of (result_state, error_message)
         - result_state: Final state dictionary after workflow execution
         - error_message: Error string if workflow fails, None if successful

Processing:
  1. Initialize the main workflow using graph.app
  2. Invoke workflow with initial_state
  3. Track progress through each node
  4. Handle errors from individual agents
  5. Return final state and any errors


===============================================================================
SECTION 4: IMPORTANT METHODS AND PARAMETERS
===============================================================================

GEMINI API INTEGRATION:

Method: google.generativeai.GenerativeModel

Parameters for Resume Parser:
  model: "gemini-2.0-flash-exp"
  Prompt: Structured JSON extraction prompt for resume features
  Safety Settings: Configured for content safety
  Temperature: 0.7 (for creativity in feature extraction)

Parameters for Job Fit Analyzer:
  model: "gemini-2.0-flash-exp"
  Prompt: Job fit analysis with structured output
  Output Format: JSON with fit_score, matching_skills, gaps

Parameters for Question Generator:
  model: "gemini-2.0-flash-exp"
  Prompt: Generate 5 personalized questions based on candidate profile
  Constraints: Balanced distribution by type and difficulty

Parameters for Answer Evaluator (Coding):
  model: "gemini-2.0-flash-exp"
  Prompt: Evaluate code solution for correctness and optimization
  Evaluation Criteria: Correctness, complexity, code quality


SENTENCE TRANSFORMERS INTEGRATION:

Method: SentenceTransformer.encode() and cosine_similarity()

Parameters for Concept Question Evaluation:
  model_name: "all-MiniLM-L6-v2" (lightweight, fast)
  Input: Reference answer and candidate answer strings
  Output: Similarity score (0-1)
  Threshold Mapping:
    0.85+ = Score 9-10
    0.70-0.84 = Score 7-8.9
    0.50-0.69 = Score 5-6.9
    <0.50 = Score 0-4.9


SCIKIT-LEARN MODEL TRAINING:

RandomForestClassifier for Experience Prediction:
  n_estimators: 100
  max_depth: 10
  random_state: 42
  test_size: 0.2

RandomForestRegressor for Resume Scoring:
  n_estimators: 100
  max_depth: 10
  random_state: 42
  test_size: 0.2


PANDAS DATA LOADING:

Method: pd.read_csv()

Job Descriptions CSV:
  Columns: job_title, job_summary, required_skills, preferred_skills,
           min_required_experience, max_required_experience, difficulty_level

Training Datasets:
  experience_level_training_dataset.csv: Skills, projects, certifications,
                                         leadership, research work, experience_level
  resume_score_training_dataset.csv: Years, skills, projects, certifications,
                                     education_level, resume_score


===============================================================================
SECTION 5: RUNNING COMMANDS
===============================================================================

SETUP AND INSTALLATION:

Step 1: Clone Repository
  Command: git clone https://github.com/Amruth22/SmartHire-AgenticAI-LangGraph.git
  Command: cd SmartHire-AgenticAI-LangGraph
  Purpose: Get project files from GitHub

Step 2: Create Virtual Environment
  Command: python -m venv venv
  On Windows: venv\Scripts\activate
  On macOS/Linux: source venv/bin/activate
  Purpose: Isolate Python environment

Step 3: Install Dependencies
  Command: pip install -r installation.txt
  Purpose: Install all required Python packages

Step 4: Configure Environment Variables
  Command: cp .env.example .env
  Then edit .env file and add Gemini API keys:
    GEMINI_API_KEY_1=your_api_key
    GEMINI_API_KEY_2=your_api_key
    GEMINI_API_KEY_3=your_api_key
    GEMINI_API_KEY_4=your_api_key
  Purpose: Set API credentials for Gemini AI

Step 5: Train ML Models
  Command: python ml/training/train_models.py
  Purpose: Pre-train ML models before running application
  Expected Output:
    - models/experience_level_model.pkl created
    - models/resume_score_model.pkl created
    - Training accuracy and test accuracy printed


RUNNING THE APPLICATION:

Command: streamlit run main.py
Purpose: Start Streamlit web application
Expected Output:
  - Local URL: http://localhost:8501
  - Can open in web browser
  - Shows three tabs: Resume Analysis, Interview QA, Scoreboard


RUNNING TESTS:

Command: pytest tests.py -v
Purpose: Run all unit tests
Expected Output: Test results with pass/fail status

Specific Test Categories:
  Command: pytest tests.py::TestResumeParser -v
  Command: pytest tests.py::TestMLModels -v
  Command: pytest tests.py::TestWorkflow -v
  Command: pytest tests.py::TestAnswerEvaluation -v


TRAINING ML MODELS MANUALLY:

Command: python ml/training/train_models.py
Purpose: Re-train ML models with updated datasets
Parameters Logged:
  - Training accuracy
  - Test accuracy
  - Model type (RandomForestClassifier/Regressor)
  - Feature list used
  - Model file path


CHECKING MODEL FILES:

Command: ls -la ml/models/ (macOS/Linux)
Command: dir ml\models\ (Windows)
Purpose: Verify trained models exist
Expected Files:
  - experience_level_model.pkl
  - resume_score_model.pkl
  - experience_level_encoder.pkl
  - resume_score_scaler.pkl
  - experience_features.pkl
  - resume_score_features.pkl


CHECKING ENVIRONMENT:

Command: python -c "import google.generativeai; print('Gemini API OK')"
Purpose: Verify Google Generative AI library is installed

Command: python -c "import sentence_transformers; print('SBERT OK')"
Purpose: Verify Sentence Transformers library is installed

Command: python -c "import langgraph; print('LangGraph OK')"
Purpose: Verify LangGraph library is installed


===============================================================================
SECTION 6: EXPECTED OUTPUT AND RESULTS
===============================================================================

RESUME ANALYSIS WORKFLOW OUTPUT:

After clicking "Start AI Analysis", the system produces:

1. Resume Features Extraction:
   Output: Parsed JSON with candidate information
   Includes: Name, email, phone, education, experience years, skills list,
             projects, certifications, leadership experience
   Display: Shows in detailed resume features expander

2. Experience Level Prediction:
   Output: One of {Junior, Mid-Level, Senior}
   Example: "Mid-Level"
   Display: Shown in metrics section

3. Resume Score:
   Output: Float between 0-10
   Example: 7.8
   Display: Shown as metric with bar chart

4. Job Fit Analysis:
   Output: JSON with fit assessment
   Content: Fit score (0-10), fit category, matching skills, missing skills,
            strengths, gaps, recommendation
   Example: {
     "job_fit": "Good Fit",
     "fit_score": 8.2,
     "reason": "Candidate has strong technical skills matching 80%..."
   }
   Display: Shown in info box and detailed analysis

5. Generated Questions:
   Output: List of 5 questions with metadata
   Each Question Includes:
     - question: The actual question text
     - type: concept/coding/experience
     - difficulty: easy/medium/hard
     - topic: Relevant skill domain
     - reference_answer: Model answer for comparison
     - evaluation_criteria: List of assessment criteria
   Display: Displayed in Interview QA tab


INTERVIEW SESSION OUTPUT:

After submitting answers, the system evaluates:

1. Answer Scores:
   Output: Individual score for each answer (0-10)
   Method: SBERT for concept, Gemini AI for coding
   Example: Concept answer scored 8.5, Coding answer scored 6.0

2. Detailed Feedback:
   For each answer:
     - Strengths: What candidate did well
     - Improvements: Areas to enhance
     - Overall feedback comment
   Example:
     Strengths: ["Clear explanation", "Good examples", "Well structured"]
     Improvements: ["More details", "Edge cases missing"]

3. Score Breakdown:
   Output: Average scores by question type
   Example:
     concept_questions_avg: 8.5
     coding_questions_avg: 6.5
     experience_questions_avg: 8.0
     overall_average: 7.8


FINAL RESULTS DISPLAYED:

Scoreboard Tab Shows:

  Overall Performance Metrics:
    Final Score: 7.8/10 (with delta from 5.0 baseline)
    Resume Score: 7.8/10
    Experience Level: Mid-Level
    Job Fit Score: 8.2/10
    Questions Answered: 5/5

  Question-wise Analysis:
    For each question: Score color-coded (green >= 8, yellow >= 6, red < 6)
    Can expand to see:
      - Original question
      - Candidate answer
      - AI feedback
      - Score breakdown

  Export Options:
    Summary Report: JSON with key metrics
    Full Report Download: Complete evaluation with all details


FINAL REPORT JSON STRUCTURE:

{
  "candidate_info": {
    "name": "John Doe",
    "email": "john.doe@email.com",
    "job_applied": "Software Engineer",
    "experience_level": "Mid-Level"
  },
  "evaluation_summary": {
    "resume_score": 7.8,
    "experience_level": "Mid-Level",
    "job_fit_score": 8.2,
    "interview_score": 7.5,
    "final_score": 7.8
  },
  "strengths": [...],
  "areas_for_improvement": [...],
  "recommendation": "Proceed to next round",
  "evaluation_date": "2024-12-20T10:30:00Z"
}


WORKFLOW EXECUTION TIMING:

Resume Analysis: 20-30 seconds
  parse_resume: 5-8 seconds (Gemini API)
  predict_experience: 0.1-0.5 seconds (ML inference)
  score_resume: 0.1-0.5 seconds (ML inference)
  analyze_job_fit: 6-10 seconds (Gemini API)
  generate_questions: 8-12 seconds (Gemini API)

Answer Evaluation: 10-15 seconds
  Semantic similarity calculation for concept answers: 2-3 seconds
  Gemini API evaluation for coding answers: 8-12 seconds
  Final score aggregation: <1 second

Total Process: 30-45 seconds from resume upload to final results


ERROR MESSAGES AND HANDLING:

Common Errors and Solutions:

1. PDF Extraction Error:
   Message: "Error extracting text from PDF: ..."
   Solution: Check PDF is readable, try different PDF file

2. API Key Error:
   Message: "API key not found or invalid"
   Solution: Verify .env file has correct Gemini API keys

3. Model Training Error:
   Message: "Failed to train models: ..."
   Solution: Check CSV files have correct columns, run train_models.py manually

4. Workflow Execution Error:
   Message: "Analysis failed: ..."
   Solution: Check all selections (designation, resume, job) are made


===============================================================================
SECTION 7: TESTING AND VALIDATION
===============================================================================

TEST CASES TO BE PASSED:

Test Case 1: test_resume_parser()
  Purpose: Validate resume PDF parsing functionality
  Input: Sample resume PDF from data/resume/ directory
  Expected Output: Complete resume_features dict with all required fields
  Validation: All 10+ feature fields populated correctly

Test Case 2: test_experience_predictor()
  Purpose: Validate ML experience level classification
  Input: Sample resume_features dict
  Expected Output: experience_level in {Junior, Mid-Level, Senior}
  Validation: Prediction matches expected category

Test Case 3: test_resume_scorer()
  Purpose: Validate resume quality scoring
  Input: Sample resume_features dict
  Expected Output: resume_score between 0-10 with breakdown
  Validation: Score is in valid range, breakdown components sum correctly

Test Case 4: test_job_fit_analyzer()
  Purpose: Validate job compatibility analysis
  Input: Resume features, job title, job description
  Expected Output: job_fit dict with score, matching skills, gaps
  Validation: Fit score 0-10, categories are valid, reasoning is present

Test Case 5: test_question_generator()
  Purpose: Validate personalized question generation
  Input: Resume features, experience level, job title
  Expected Output: 5 questions with balanced type distribution
  Validation: Questions > 0, types are valid, all have reference answers

Test Case 6: test_answer_evaluator_concept()
  Purpose: Validate semantic similarity evaluation for concept questions
  Input: Reference answer, candidate answer
  Expected Output: Score 0-10 with SBERT similarity
  Validation: Score reflects semantic similarity accurately

Test Case 7: test_answer_evaluator_coding()
  Purpose: Validate Gemini AI evaluation for coding questions
  Input: Code solution, reference solution, question
  Expected Output: Score 0-10 with code analysis
  Validation: Evaluation considers correctness, complexity, quality

Test Case 8: test_main_workflow()
  Purpose: Validate complete resume analysis workflow
  Input: Initial state with resume_text, job_description, job_title
  Expected Output: Final state with all analysis results
  Validation: All workflow nodes execute successfully

Test Case 9: test_evaluation_workflow()
  Purpose: Validate answer evaluation workflow
  Input: State with questions and answers
  Expected Output: State with scored answers and final_score
  Validation: Final score calculated correctly

Test Case 10: test_ml_model_training()
  Purpose: Validate ML model training and persistence
  Input: Training CSV files
  Expected Output: Trained models saved to ml/models/ directory
  Validation: Model files created and loadable


TEST EXECUTION COMMANDS:

Run All Tests:
  Command: pytest tests.py -v

Run Specific Test File:
  Command: pytest tests.py::TestResumeParser -v

Run Test with Output:
  Command: pytest tests.py -v -s

Run Test with Coverage:
  Command: pytest tests.py --cov=. --cov-report=html


PERFORMANCE BENCHMARKS:

Resume Parsing: Should complete in < 10 seconds
Experience Prediction: Should complete in < 1 second
Resume Scoring: Should complete in < 1 second
Job Fit Analysis: Should complete in < 15 seconds
Question Generation: Should complete in < 15 seconds
Answer Evaluation (per answer): Should complete in < 3 seconds

Total Workflow: Should complete in 30-45 seconds


===============================================================================
SECTION 8: CONFIGURATION AND SETUP
===============================================================================

ENVIRONMENT FILE (.env) TEMPLATE:

GEMINI_API_KEY_1=your_gemini_api_key_1
GEMINI_API_KEY_2=your_gemini_api_key_2
GEMINI_API_KEY_3=your_gemini_api_key_3
GEMINI_API_KEY_4=your_gemini_api_key_4

GEMINI_MODEL=gemini-2.0-flash-exp

DEBUG=false
LOG_LEVEL=INFO


DEPENDENCIES (from installation.txt):

Core Framework:
  streamlit: Web application framework
  langgraph: Multi-agent workflow orchestration
  langchain: LLM framework
  langchain-core: Core LangChain utilities
  langchain-google-genai: Google Gemini integration
  google-generativeai: Gemini API client

Machine Learning:
  scikit-learn: ML model training and inference
  pandas: Data manipulation
  joblib: Model persistence
  numpy: Numerical computing

NLP and Embeddings:
  sentence-transformers: Semantic similarity
  transformers: Pre-trained models
  sentencepiece: Tokenization
  huggingface-hub: Model hub access
  faiss-cpu: Vector search

Document Processing:
  pymupdf: PDF text extraction
  PyPDF2: PDF manipulation
  deep-translator: Text translation

Development:
  pytest: Unit testing framework
  python-dotenv: Environment variable loading


REQUIRED CSV COLUMNS:

job_descriptions.csv:
  Columns: job_title, job_summary, required_skills, preferred_skills,
           min_required_experience, max_required_experience, difficulty_level

experience_level_training_dataset.csv:
  Columns: skills_count, projects_count, certifications_count,
           leadership_experience, has_research_work, experience_level

resume_score_training_dataset.csv:
  Columns: total_experience_years, skills_count, projects_count,
           certifications_count, education_level, resume_score


===============================================================================
SECTION 9: DATA AND RESOURCES
===============================================================================

AVAILABLE TEST DATA:

Resume Candidates by Role:

1. Data Engineer (5 candidates):
   - Abhishek_Maurya.pdf
   - Jebakumar_Selvaraj.pdf
   - KOKILA_R.pdf
   - Sundhareswaran_Subramani.pdf
   - Tamilarasi_Ravichandran.pdf

2. Software Developer (5 candidates):
   - Aashik.pdf
   - Akhil_K_S.pdf
   - Gokul-J.pdf
   - Hari_Prashath.pdf
   - Ponmani_B.pdf

3. Software Engineer (2 candidates):
   - Gokul_Chakkarvarthi.pdf
   - Rajeswari__Raju.pdf

4. Test Engineer (3 candidates):
   - DIVYA_M.pdf
   - Tamil_Maran.pdf
   - Tulasimaniv.pdf

Total: 15 real candidate resumes for testing


Available Job Roles:

  Software Engineer
  Data Engineer
  Test Engineer
  Frontend Developer
  DevOps Engineer
  Data Scientist
  Product Manager
  Junior Developer


TECHNOLOGY STACK:

Core Technologies:
  Python 3.8+
  LangGraph 0.2.50
  Streamlit (Latest)
  Google Gemini API

ML Technologies:
  Scikit-learn (ML models)
  Sentence-BERT (Semantic similarity)

APIs and Services:
  Google Gemini 2.0 Flash API
  HuggingFace Model Hub

Development Tools:
  Pytest (Testing)
  Git (Version control)


===============================================================================
SECTION 10: KEY BENEFITS AND OUTCOMES
===============================================================================

TIME REDUCTION:
  Before: 20-40 hours per hire on screening
  After: 30-45 minutes for complete evaluation
  Impact: 95% reduction in screening time

COST REDUCTION:
  Before: 4000+ per hire (screening and interview time)
  After: <500 per hire (API costs only)
  Impact: 87% reduction in hiring cost

QUALITY IMPROVEMENTS:
  Consistency: Standardized evaluation across all candidates
  Fairness: Reduced unconscious bias
  Accuracy: ML models with 85-90% accuracy
  Comprehensive: Multiple assessment dimensions

PROCESS IMPROVEMENTS:
  Automation: No manual resume review needed
  Speed: Results in minutes not days
  Scalability: Handle 100+ candidates in parallel
  Traceability: Complete audit trail of evaluations

CANDIDATE EXPERIENCE:
  Fast feedback: Results within hours
  Transparent process: Clear evaluation criteria
  Objective scoring: Data-driven assessment
  Professional: Consistent, standardized approach


===============================================================================
SECTION 11: ARCHITECTURE OVERVIEW
===============================================================================

WORKFLOW ARCHITECTURE:

Input Stage:
  Candidate Resume (PDF) -> PDF Text Extraction -> Raw Resume Text
  Job Description (CSV) -> Load Job Specifications
  Job Title Selection -> Identify Target Role

Processing Stage:
  Main Workflow:
    Resume Parser Node -> Extract structured features
         |
    Experience Predictor Node -> Classify experience level
         |
    Resume Scorer Node -> Score quality 0-10
         |
    Job Fit Analyzer Node -> Analyze compatibility
         |
    Question Generator Node -> Create interview questions
         |
    [Pause for User Input] -> Candidate answers questions
         |
    Evaluation Workflow:
         Answer Evaluator Node -> Score answers with AI/SBERT
         |
    Result Aggregation -> Calculate final score

Output Stage:
  Final Report -> JSON with all evaluation results
  Display Results -> Streamlit interface with metrics
  Export Options -> Download JSON report


STATE FLOW:

Initial State:
  resume_text: "Full resume text from PDF..."
  job_description: "Job requirements and description..."
  job_title: "Target job role..."
  candidate_name: ""
  resume_features: None
  experience_level: None
  resume_score: None
  job_fit: None
  questions: []
  answers: []
  final_score: None
  current_step: "start"

After parse_resume:
  + resume_features: {full_name, email, skills, experience_years, ...}
  + candidate_name: "John Doe"
  + current_step: "parse_resume"

After predict_experience:
  + experience_level: "Mid-Level"
  + current_step: "predict_experience"

After score_resume:
  + resume_score: 7.8
  + current_step: "score_resume"

After analyze_job_fit:
  + job_fit: {fit_score, matching_skills, gaps, ...}
  + current_step: "analyze_job_fit"

After generate_questions:
  + questions: [5 questions with metadata]
  + current_step: "generate_questions"

After user submits answers:
  + answers: [5 answers with content]
  + current_step: "answers_submitted"

After evaluate_answers:
  + answers: [5 answers with scores and feedback]
  + final_score: 7.8
  + current_step: "completed"


===============================================================================
SECTION 12: QUALITY GATES AND DECISION THRESHOLDS
===============================================================================

QUALITY GATES:

Gate 1 - Resume Parsing Success:
  Threshold: 100% (All required fields extracted)
  Pass Condition: resume_features has all fields
  Action if Fail: Stop workflow, show error
  Action if Pass: Proceed to Experience Prediction

Gate 2 - Experience Prediction Confidence:
  Threshold: >= 70% confidence score
  Pass Condition: Model prediction confidence > 0.70
  Action if Fail: Use rule-based fallback
  Action if Pass: Proceed to Resume Scoring

Gate 3 - Resume Quality Score:
  Threshold: >= 5.0/10
  Pass Condition: resume_score >= 5.0
  Action if Fail: Continue but flag as lower quality
  Action if Pass: Proceed to Job Fit Analysis

Gate 4 - Job Fit Assessment:
  Threshold: >= 6.0/10 for "Moderate Fit" or better
  Pass Condition: job_fit_score >= 6.0
  Action if Fail: Generate warning but continue
  Action if Pass: Proceed to Question Generation

Gate 5 - Question Generation:
  Threshold: Minimum 5 questions
  Pass Condition: len(questions) >= 5
  Action if Fail: Regenerate questions
  Action if Pass: Ready for interview

Gate 6 - Answer Submission:
  Threshold: All 5 questions answered
  Pass Condition: All answer fields non-empty
  Action if Fail: Show error, require all answers
  Action if Pass: Proceed to Evaluation

Gate 7 - Final Score Calculation:
  Threshold: >= 6.0/10 for "Proceed to Next Round"
  Pass Condition: final_score >= 6.0
  Recommendation: "Proceed" if >= 6.0, "Review" if 4-6, "Reject" if < 4


===============================================================================
CONCLUSION
===============================================================================

SmartHire is a comprehensive AI-powered hiring system that combines:

1. Multi-Agent Architecture: Specialized agents for different hiring tasks
2. Machine Learning: Trained models for experience and quality prediction
3. Large Language Models: Gemini AI for complex analysis and generation
4. Semantic Intelligence: SBERT for answer evaluation
5. State Management: Centralized workflow orchestration via LangGraph

The system successfully automates the entire hiring screening process, from
resume parsing to interview evaluation, reducing time-to-hire from weeks to
hours while improving consistency and fairness.

Key Deliverables:
  Resume Analysis: Structured feature extraction
  Experience Prediction: ML-based classification
  Quality Assessment: Comprehensive scoring
  Job Fit Analysis: AI-powered compatibility
  Interview Generation: Personalized questions
  Answer Evaluation: Semantic and AI-based assessment

Expected Results:
  Processing Time: 30-45 seconds per candidate
  Accuracy: 85-90% on ML predictions
  User Satisfaction: 95%+ confidence in evaluations
  Cost Savings: 87% reduction in screening costs
  Time Savings: 95% reduction in screening time

---

Document Created: 2024
System: SmartHire - Agentic AI Interview System
Architecture: LangGraph Multi-Agent Workflow
