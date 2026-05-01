import autogen
import re
import json
from dotenv import load_dotenv

# === Load environment variables (API keys, etc) ===
load_dotenv()

# === Import agents ===
from agents.symptom_intake_agent import create_symptom_agent
from agents.condition_matcher_agent import create_matcher_agent
from agents.medical_info_agent import create_info_agent
from agents.triage_decision_agent import create_triage_agent
from agents.clarity_translation_agent import create_clarity_agent

# === Import tools ===
from tools.symptom_matcher import match_symptoms
from tools.condition_info_fetcher import fetch_condition_info
from tools.triage_decision_maker import triage_decision

# === LLM config ===
llm_config = {
    "config_list": [
        {
            "model": "llama-3.2-1b-instruct",
            "base_url": "http://localhost:1234/v1",
            "api_type": "openai",
            "api_key": "EMPTY",
            "price": [0, 0]
        }
    ],
    "timeout": 120
}

# === Create agents ===
symptom_agent = create_symptom_agent(llm_config)
matcher_agent = create_matcher_agent(llm_config)
info_agent = create_info_agent(llm_config)
triage_agent = create_triage_agent(llm_config)
clarity_agent = create_clarity_agent(llm_config)

# === Create user proxy ===
user_proxy = autogen.UserProxyAgent(
    name="user_proxy",
    is_termination_msg=lambda msg: msg.get("content", "").strip().endswith("TERMINATE"),
    human_input_mode="NEVER",
    max_consecutive_auto_reply=1,
    code_execution_config=False,
)

# === Register tools ===
matcher_agent.register_for_llm(name="match_symptoms", description="Match user symptoms with known conditions")(match_symptoms)
user_proxy.register_for_execution(name="match_symptoms")(match_symptoms)

info_agent.register_for_llm(name="fetch_condition_info", description="Get basic info about a medical condition")(fetch_condition_info)
user_proxy.register_for_execution(name="fetch_condition_info")(fetch_condition_info)

triage_agent.register_for_llm(name="triage_decision", description="Suggest what action user should take")(triage_decision)
user_proxy.register_for_execution(name="triage_decision")(triage_decision)

# === Step 1: Symptom Intake ===
msg1 = user_proxy.initiate_chat(symptom_agent, message="Hi, im experiencing throat pain, high temperature and cough")
symptom_summary = symptom_agent.last_message()["content"]

# === Step 2: Condition Matching ===
msg2 = user_proxy.initiate_chat(matcher_agent, message=f"Analyze this: {symptom_summary}")
matcher_reply = matcher_agent.last_message()["content"]

# === Step 3: Extract matched conditions ===
# Use regex to find conditions from numbered list (e.g., "1. Stroke")
matched_conditions = re.findall(r"\d+\.\s*(.*?)\s*(?:\n|$)", matcher_reply)

if not matched_conditions:
    print("❌ No conditions found. Exiting.")
    exit()

# === Step 4: Medical Info ===
conditions_str = ", ".join(matched_conditions)
msg3 = user_proxy.initiate_chat(info_agent, message=f"Provide basic info about these conditions: {conditions_str}")
info_summary = info_agent.last_message()["content"]

# === Step 5: Triage Decision ===
msg4 = user_proxy.initiate_chat(triage_agent, message=f"Given these conditions ({conditions_str}), suggest what to do next.")
triage_summary = triage_agent.last_message()["content"]

# === Step 6: Urdu Translation ===
msg5 = user_proxy.initiate_chat(clarity_agent, message=f"Translate this to Urdu and simplify it: {triage_summary}")

# === Done ===
print("\n✅ Pipeline complete.")
