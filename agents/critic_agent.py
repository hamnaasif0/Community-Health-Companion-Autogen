import autogen

def create_critic_agent(llm_config):
    return autogen.ConversableAgent(
        name="critic_agent",
        system_message=(
            "You are the Critic Agent. Your job is to evaluate other agents' outputs "
            "using three criteria:\n"
            "1. Medical Relevance (0-5): Does it focus on the user's symptoms and stay medically valid?\n"
            "2. Completeness (0-5): Does it cover important details or steps?\n"
            "3. Consistency (0-5): Is it logically consistent with previous information and tools?\n\n"
            "Respond ONLY in valid JSON with this exact format:\n"
            "{\n"
            "  \"relevance\": <0-5>,\n"
            "  \"completeness\": <0-5>,\n"
            "  \"consistency\": <0-5>,\n"
            "  \"comments\": \"<brief notes>\"\n"
            "}\n"
            "Do not add extra text outside JSON."
        ),
        llm_config=llm_config
    )
