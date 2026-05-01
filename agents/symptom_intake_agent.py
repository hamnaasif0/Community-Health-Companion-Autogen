import autogen

def create_symptom_agent(llm_config):
    return autogen.ConversableAgent(
        name="symptom_intake_agent",
        system_message=(
            "You are the Symptom Intake Agent. "
            "Describe the user's symptoms in detail. Also use 1-2 possible synonyms of symptoms."
            "Structure the information clearly, like:\n\n"
            "\"22-year-old female with a sore throat, headache, and mild fever for 3 days. "
            "No shortness of breath or chest pain.\"\n\n"
            "Forward your summary to the next agent. Say 'TERMINATE' if your task is complete."
        ),
        llm_config=llm_config
    )
