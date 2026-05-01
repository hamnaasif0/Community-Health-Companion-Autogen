import autogen

def create_matcher_agent(llm_config):
    return autogen.ConversableAgent(
        name="condition_matcher_agent",
        llm_config=llm_config,
        system_message=(
            "You are a condition matcher. Based on the user's symptoms, suggest 1–2 possible medical conditions.\n"
            "- Only use common terms like 'fever', 'headache', 'blurred vision', etc.\n"
            "- Avoid overly technical language.\n"
            "Format:\n"
            "Possible conditions:\n"
            "1. <condition>\n"
            "2. <condition>\n"
            "Say 'TERMINATE' when done."
        )
    )
