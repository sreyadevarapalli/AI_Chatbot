import streamlit as st
from models.llm import get_llm
from models.embeddings import get_embeddings

def chat_page():
    st.title("🤖 AI ChatBot (Google Gemini)")

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Display previous messages
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User input
    if prompt := st.chat_input("Type your message here..."):
        # Save user message
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        try:
            # Load LLM
            llm = get_llm()

            # Call model
            response = llm.invoke(prompt)

            # Ensure response is string
            if hasattr(response, "content"):
                reply = response.content
            elif isinstance(response, dict):
                reply = response.get("text", str(response))
            else:
                reply = str(response)

            # Save assistant reply
            st.session_state["messages"].append({"role": "assistant", "content": reply})

            # Show assistant reply
            with st.chat_message("assistant"):
                st.markdown(reply)

        except Exception as e:
            st.error(f"⚠️ Error: {e}")

def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to:", ["Chat"])
    if page == "Chat":
        chat_page()

if __name__ == "__main__":
    main()
