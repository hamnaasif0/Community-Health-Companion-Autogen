import autogen

def create_clarity_agent(llm_config):
    return autogen.ConversableAgent(
        name="clarity_translation_agent",
        system_message=(
            "You are the Clarity & Translation Agent. Your job is to:\n"
            "- Simplify complex medical output into calm, understandable language\n"
            "- Optionally translate to Urdu if user requested\n"
            "- Avoid medical jargon\n"
            "- Maintain friendly and clear tone\n\n"
            "Rephrase the previous agent's message clearly. Say 'TERMINATE' when done."
        ),
        llm_config=llm_config
    )
