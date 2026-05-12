import streamlit as st
import requests

WEBHOOK_URL = "https://agentonline-u29564.vm.elestio.app/webhook-test/4947adbf-0255-4950-aa46-771c43dd94d5"

st.set_page_config(page_title="Content Idea", page_icon="💡")
st.title("💡 Content Idea")

content = st.text_input("Content idea", placeholder="e.g. 10 AI tools for small businesses")
submit = st.button("Post to webhook")

if submit:
    if not content.strip():
        st.error("Please enter a content idea.")
    else:
        payload = {"content_idea": content.strip()}
        try:
            with st.spinner("Posting..."):
                resp = requests.post(WEBHOOK_URL, json=payload, headers={"Content-Type": "application/json"}, timeout=15)
                resp.raise_for_status()
            st.success("Posted to webhook successfully.")
            # show any response body if present
            try:
                st.json(resp.json())
            except Exception:
                if resp.text:
                    st.text(resp.text)
        except requests.RequestException as e:
            st.error(f"Post failed: {e}")
