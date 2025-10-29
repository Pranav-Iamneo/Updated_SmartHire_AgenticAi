from langgraph.graph import StateGraph, END
from state import CandidateState
from agents.resume_parser import parse_resume
from ml.agents.experience_predictor import predict_experience
from ml.agents.resume_scorer import predict_resume_score
from agents.job_fit_analyzer import analyze_job_fit
from agents.question_generator import generate_questions
from agents.answer_evaluator import evaluate_answers

def create_workflow():
    """Create and configure the main LangGraph workflow"""
    
    # Initialize the graph
    workflow = StateGraph(CandidateState)
    
    # Add nodes (agents) - Main workflow
    workflow.add_node("parse_resume", parse_resume)
    workflow.add_node("predict_experience", predict_experience)
    workflow.add_node("score_resume", predict_resume_score)
    workflow.add_node("analyze_job_fit", analyze_job_fit)
    workflow.add_node("generate_questions", generate_questions)
    
    # Add sequential edges for main workflow
    workflow.add_edge("parse_resume", "predict_experience")
    workflow.add_edge("predict_experience", "score_resume")
    workflow.add_edge("score_resume", "analyze_job_fit")
    workflow.add_edge("analyze_job_fit", "generate_questions")
    workflow.add_edge("generate_questions", END)  # End after questions generated
    
    # Set entry point
    workflow.set_entry_point("parse_resume")
    
    return workflow.compile()

def create_evaluation_workflow():
    """Create workflow for answer evaluation only"""
    
    workflow = StateGraph(CandidateState)
    workflow.add_node("evaluate_answers", evaluate_answers)
    workflow.add_edge("evaluate_answers", END)
    workflow.set_entry_point("evaluate_answers")
    
    return workflow.compile()

# Create the compiled workflows
app = create_workflow()
evaluation_app = create_evaluation_workflow()