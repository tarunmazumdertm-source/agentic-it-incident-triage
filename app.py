"""Local demo for Agentic IT Incident Triage."""
import streamlit as st
from common import json_ready
from incident_agent import run

st.set_page_config(page_title="Agentic IT Incident Triage",layout="wide")
st.title("Agentic IT Incident Triage")
st.caption("Synthetic data | Educational business case | Human review")
st.info("Bounded AI tool-use workflow for IT incident investigation with human approval.")
use_llm=st.sidebar.checkbox("Use configured local Ollama model",disabled=not True)
if st.button("Run evaluation",type="primary"):
    try:
        with st.spinner("Running the demo"):
            result=json_ready(run(use_llm=use_llm))
        st.subheader("Evaluation")
        st.json(result["evaluation"])
        st.subheader("Decision support")
        st.write(result["decision"])
        with st.expander("Full example outputs"):
            st.json(result)
    except Exception as exc:
        st.error(str(exc))
