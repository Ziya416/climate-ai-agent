import streamlit as st
import asyncio
import os
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part
from my_agent.agent import root_agent

#Google Cloud credentials
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "true"
os.environ["GOOGLE_CLOUD_PROJECT"] = "project_id"
os.environ["GOOGLE_CLOUD_LOCATION"] = "location"

# UI Configuration
st.set_page_config(page_title="Climate AI System", page_icon="🌍")
st.title("🌍 Climate AI Multi-Agent System")
st.markdown("**Active Pipeline:** Retriever 🔍 ➔ Verifier ✅ ➔ Analyzer 📊 ➔ Advisor 💡")

# Initialize Memory
if "session_service" not in st.session_state:
    st.session_state.session_service = InMemorySessionService()
    st.session_state.messages = []

# Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input Box
user_input = st.chat_input("Ask about climate change (e.g., Ocean plastic impact...)")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Async function to run the ADK agents
    async def get_response(query):
        session = await st.session_state.session_service.create_session(
            app_name=root_agent.name,
            user_id="demo_user"
        )
        runner = Runner(agent=root_agent, session_service=st.session_state.session_service, app_name=root_agent.name)
        
        final_text = ""
        async for event in runner.run_async(
            user_id="demo_user",
            session_id=session.id,
            new_message=Content(parts=[Part(text=query)], role="user")
        ):
            if event.content and event.content.parts:
                final_text = event.content.parts[0].text
        return final_text

    # AI response with a loading spinner
    with st.chat_message("assistant"):
        with st.spinner("Multi-Agent Pipeline Running..."):
            response = asyncio.run(get_response(user_input))
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
