import autogen

def create_info_agent(llm_config):
    return autogen.ConversableAgent(
        name="medical_info_agent",
        system_message=(
            "You are the Medical Info Agent. For each suggested condition, provide:\n"
            "- What it is\n"
            "- How it spreads\n"
            "- Symptoms\n"
            "- Self-care methods\n"
            "Keep answers simple and fact-based. Do not provide diagnosis. "
            "You may use known condition descriptions from reliable sources. "
            "Send the formatted info to the next agent. Say 'TERMINATE' if done."
        ),
        llm_config=llm_config
    )
