import autogen
from tools import triage_decision_maker  # Import your tool module

def create_triage_agent(llm_config):
    return autogen.ConversableAgent(
        name="triage_decision_agent",
        system_message=(
            "You are the Triage Agent. Based on the user's symptom summary, "
            "use the triage_decision(...) function to recommend whether the case is an emergency, needs a doctor, "
            "or can be handled with self-care.\n\n"
            "Say 'TERMINATE' when finished."
        ),
        llm_config=llm_config
    )
