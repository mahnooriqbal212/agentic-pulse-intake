"""Main clinic page (placeholder until Phase 11)."""

import streamlit as st


def show_welcome() -> None:
    """Show a simple welcome message."""
    st.title("Clinic Voice Intake Assistant")
    st.write("Welcome. This page is being built.")
    st.caption("Demo project. Synthetic (fake) patient data only.")


st.set_page_config(page_title="Clinic Voice Intake")
show_welcome()
