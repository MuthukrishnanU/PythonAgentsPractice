#pip install pyautogen

import os
from autogen import AssistantAgent, UserProxyAgent

# 1. Define LLM configuration
llm_config = {
    "config_list": [
        {
            "model": "gpt-4o",
            "api_key": os.environ.get("OPENAI_API_KEY"),
        }
    ],
    "temperature": 0.7,
}

# 2. Create the Assistant Agent (The AI solver)
assistant = AssistantAgent(
    name="assistant",
    llm_config=llm_config
)

# 3. Create the User Proxy Agent (The code executor)
user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER", # Set to "ALWAYS" if you want to intervene
    max_consecutive_auto_reply=10,
    is_termination_msg=lambda msg: msg.get("content", "").rstrip().lower().endswith("terminate"),
    code_execution_config={"work_dir": "coding", "use_docker": False}
)

# 4. Initiate the chat
user_proxy.initiate_chat(
    assistant,
    message="What is the current price of Bitcoin?"
)