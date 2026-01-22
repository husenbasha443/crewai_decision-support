from crewai_decision_support.crew import CrewaiDecisionSupport

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI-powered customer support chatbot',
    }

    try:
        CrewaiDecisionSupport().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
