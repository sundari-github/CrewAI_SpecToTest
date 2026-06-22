#!/usr/bin/env python
import sys
import warnings
from pathlib import Path
import PyPDF2

from datetime import datetime

from spec_to_test_crew.crew import SpecToTestCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information


def extract_pdf_text(pdf_path: str) -> str:
    """Extract text from PDF file."""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text
    except FileNotFoundError:
        print(f"ERROR: PDF file not found at {pdf_path}")
        return ""


def run():
    """
    Run the crew.
    """

    # Get the user story description from command line arguments
    if len(sys.argv) < 2:
        print('Usage: uv run run_crew "<user_story_description>"')
        sys.exit(1)

    user_story_description = " ".join(sys.argv[1:]) 

    # Load API spec from PDF if available
    # Path(__file__) resolves to the exact file-name/location of the current file, which is main.py in this case. We then navigate up to the root of the project and into the knowledge/ folder to find the PDF spec.
    knowledge_dir = Path(__file__).resolve().parent.parent.parent / "knowledge"
    pdf_files = list(knowledge_dir.glob("*.pdf"))
    
    api_spec_text = ""
    if pdf_files:
        api_spec_text = extract_pdf_text(str(pdf_files[0]))
        print(f"[INFO] Loaded API spec from: {pdf_files[0].name}\n")
    else:
        print("[WARNING] No PDF found in knowledge/ folder. Place your API spec PDF there.\n")

    inputs = {
        'user_story_brief': user_story_description,
        'api_specification': api_spec_text
    }

    try:
        crew_obj = SpecToTestCrew()
        print("[INFO] Starting crew execution...\n")
        
        # Capture and log LLM configuration for each agent
        llm_info = {
            'requirements_analyst': str(crew_obj.requirements_analyst().llm),
            'qa_lead': str(crew_obj.qa_lead().llm),
            'test_engineer': str(crew_obj.test_engineer().llm),
            'reviewer': str(crew_obj.reviewer().llm)
        }
        
        # Print to console
        for agent_name, llm_config in llm_info.items():
            print(f"{agent_name}: {llm_config}")
        
        # Write to a separate file for easy inspection
        log_file = Path(__file__).resolve().parent.parent.parent / "agent_models.log"
        with open(log_file, 'w') as f:
            f.write("LLM Configuration for Agents\n")
            f.write("=" * 50 + "\n\n")
            for agent_name, llm_config in llm_info.items():
                f.write(f"{agent_name}:\n  {llm_config}\n\n")
        
        print(f"\n[INFO] LLM configuration saved to: {log_file}\n")
        input("[INFO] Agents initialized. Press Enter to kickoff the crew...")
        SpecToTestCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        SpecToTestCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        SpecToTestCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        SpecToTestCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = SpecToTestCrew().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
