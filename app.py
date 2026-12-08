
import streamlit as st

from io import BytesIO
from html import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from tools.pdf_text_extractor import extract_pdf_text
from deep_agent.deep_agent import run_agent

from database.crud import (
    save_review,
    get_latest_review,
    save_chat_message,
    get_chat_history
)

from schemas.review_schema import ReviewResponse

from chat.chat_chain import get_chat_response

import hashlib

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Project Proposal Review Agent",
    page_icon="📑",
    layout="wide"
)

st.title("AI-Powered Project Proposal Review Agent")



st.write(
    "Upload organizational guidelines and an employee "
    "project proposal to receive an AI-powered review."
)

# Load latest review from PostgreSQL
if "review_result" not in st.session_state:

    latest_review = get_latest_review()

    if latest_review:

        st.session_state.review_result = (
            ReviewResponse.model_validate(
                latest_review.review_data
            )
        )

        st.session_state.guidelines_name = (
            latest_review.guideline_filename
        )

        st.session_state.proposal_name = (
            latest_review.proposal_filename
        )
        st.session_state.review_id = latest_review.id

        st.session_state.guidelines_text = latest_review.guidelines_text

        st.session_state.proposal_text = latest_review.proposal_text

# --------------------------------------------------
# 2. PDF GENERATION FUNCTION
# --------------------------------------------------

def create_pdf(title, content):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(escape(title), styles["Title"])
    )

    elements.append(Spacer(1, 20))

    for line in content.split("\n"):

        line = line.strip()

        if not line:
            elements.append(Spacer(1, 8))
            continue

        safe_line = escape(line)

        elements.append(
            Paragraph(
                safe_line,
                styles["BodyText"]
            )
        )

        elements.append(Spacer(1, 5))

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


# --------------------------------------------------
# 3. PDF UPLOAD
# --------------------------------------------------

st.header("Upload Documents")

col1, col2 = st.columns(2)

with col1:

    guidelines_file = st.file_uploader(
        "Upload Standard Guidelines PDF",
        type=["pdf"],
        key="guidelines"
    )

with col2:

    proposal_file = st.file_uploader(
        "Upload Employee Proposal PDF",
        type=["pdf"],
        key="proposal"
    )

# Detect new document uploads
if guidelines_file and proposal_file:

    current_fingerprint = hashlib.sha256(
        guidelines_file.getvalue()
        + proposal_file.getvalue()
    ).hexdigest()

    if current_fingerprint != st.session_state.get(
        "active_upload_fingerprint"
    ):

        # Clear previous active session data
        for key in [
            "review_result",
            "improved_result",
            "guidelines_text",
            "proposal_text",
            "review_id"
        ]:
            st.session_state.pop(key, None)

        st.session_state.active_upload_fingerprint = (
            current_fingerprint
        )



# --------------------------------------------------
# 4. REVIEW BUTTON
# --------------------------------------------------

if st.button(
    "Review Proposal",
    type="primary",
    use_container_width=True
):

    if guidelines_file is None or proposal_file is None:

        st.error("Please upload both PDF documents.")

    else:

        try:

            with st.spinner("Extracting PDF content..."):

                guidelines_data = extract_pdf_text(
                    guidelines_file.getvalue(),
                    guidelines_file.name
                )

                proposal_data = extract_pdf_text(
                    proposal_file.getvalue(),
                    proposal_file.name
                )

            if not guidelines_data["full_text"].strip():
                raise ValueError(
                    "No readable text found in guidelines PDF."
                )

            if not proposal_data["full_text"].strip():
                raise ValueError(
                    "No readable text found in proposal PDF."
                )

            st.session_state.guidelines_text = (
                guidelines_data["full_text"]
            )

            st.session_state.proposal_text = (
                proposal_data["full_text"]
            )

            st.session_state.guidelines_name = (
                guidelines_file.name
            )

            st.session_state.proposal_name = (
                proposal_file.name
            )

            with st.spinner(
                "Deep Agent is reviewing your proposal..."
            ):

                review_result = run_agent(
                    guidelines_text=guidelines_data["full_text"],
                    proposal_text=proposal_data["full_text"],
                    task="review"
                )

            st.session_state.review_result = review_result

            saved_review=save_review(
                    guideline_filename=guidelines_file.name,
                    proposal_filename=proposal_file.name,
                    review_response=review_result,
                    guidelines_text=guidelines_data["full_text"],
                    proposal_text=proposal_data["full_text"]
                )

            st.session_state.review_id=saved_review.id
            
            

            st.session_state.improved_result = None

            st.success("Proposal review completed!")

        except Exception as error:

            st.error(f"Error: {error}")


# --------------------------------------------------
# 5. DISPLAY REVIEW REPORT
# --------------------------------------------------

if "review_result" in st.session_state:

    st.divider()

    st.header("Proposal Review Report")

    result = st.session_state.review_result

    st.subheader("Document Overview")
    st.write(result.document_overview)

    st.subheader("Overall Summary")
    st.write(result.overall_summary)

    
    st.subheader("Review Findings")

    for finding in result.findings:

        with st.expander(
            f"{finding.requirement_id} - {finding.status}"
        ):
            st.write("Requirement:", finding.requirement_description)
            st.write("Evidence:", finding.evidence)
            st.write("Proposal Page:", finding.proposal_page)
            st.write("Guideline Evidence:", finding.guideline_evidence)
            st.write("Guideline Page:", finding.guideline_page)
            st.write("Explanation:", finding.explanation)
            st.write("Confidence:", finding.confidence_level)
            st.write("Recommendation:", finding.recommendation)
    st.subheader("Final Conclusion")
    st.write(result.final_conclusion)   


    def format_review_response(result):
        lines = [
        "DOCUMENT OVERVIEW",
        result.document_overview,
        "",
        "OVERALL SUMMARY",
        result.overall_summary,
        "",
        "REVIEW FINDINGS"
    ]

        for finding in result.findings:
            lines.extend([
            "",
            f"Requirement ID: {finding.requirement_id}",
            f"Requirement: {finding.requirement_description}",
            f"Status: {finding.status}",
            f"Evidence: {finding.evidence}",
            f"Proposal Page: {finding.proposal_page}",
            f"Guideline Evidence: {finding.guideline_evidence}",
            f"Guideline Page: {finding.guideline_page}",
            f"Explanation: {finding.explanation}",
            f"Confidence: {finding.confidence_level}",
            f"Recommendation: {finding.recommendation}"
        ])

        lines.extend([
        "",
        "FINAL CONCLUSION",
        result.final_conclusion
    ])

        return "\n".join(lines)        


    report_pdf = create_pdf(
        "Project Proposal Review Report",
         format_review_response(st.session_state.review_result)
    )

    st.download_button(
        label="Download Review Report PDF",
        data=report_pdf,
        file_name="proposal_review_report.pdf",
        mime="application/pdf",
        use_container_width=True
    )


# --------------------------------------------------
# 6. PROPOSAL IMPROVEMENT
# --------------------------------------------------

if "review_result" in st.session_state:

    st.divider()

    st.header("Improve Project Proposal")

    st.write(
        "Generate an improved proposal based on the "
        "review findings. Missing factual information "
        "will not be invented."
    )

    if st.button(
        "Generate Improved Proposal",
        type="primary"
    ):

        try:

            with st.spinner(
                "Generating improved proposal..."
            ):

                improved_result = run_agent(

                    guidelines_text=(
                        st.session_state.review_result
                    ),

                    proposal_text=(
                        st.session_state.proposal_text
                    ),

                    task="improve"
                )

                st.session_state.improved_result = (
                    improved_result
                )

        except Exception as error:

            st.error(f"Improvement error: {error}")


# --------------------------------------------------
# 7. DISPLAY IMPROVED PROPOSAL
# --------------------------------------------------

if st.session_state.get("improved_result"):

    st.divider()

    st.header("Improved Proposal")

    st.markdown(
        st.session_state.improved_result
    )

    improved_pdf = create_pdf(
        "Improved Project Proposal",
        st.session_state.improved_result
    )

    st.download_button(
        label="Download Improved Proposal PDF",
        data=improved_pdf,
        file_name="improved_proposal.pdf",
        mime="application/pdf",
        use_container_width=True
    )


# --------------------------------------------------
# 8. EMPLOYEE CHAT
# --------------------------------------------------

if "review_id" in st.session_state:

    st.divider()
    st.header("💬 Ask About Your Proposal")

    # Retrieve conversation for the current review
    chat_history = get_chat_history(
        st.session_state.review_id
    )

    # Display previous messages
    for message in chat_history:

        with st.chat_message(message.role):
            st.markdown(message.content)

    # Employee question input
    question = st.chat_input(
        "Ask a question about your proposal or review..."
    )

    if question:

        # Display employee question
        with st.chat_message("user"):
            st.markdown(question)

        # Save employee question
        save_chat_message(
            review_id=st.session_state.review_id,
            role="user",
            content=question
        )

        # Generate AI answer
        try:

            with st.spinner("Thinking..."):

                # Get updated conversation history
                updated_history = get_chat_history(
                    st.session_state.review_id
                )

                # Convert database objects to dictionaries
                history_for_chain = [
                    {
                        "role": message.role,
                        "content": message.content
                    }
                    for message in updated_history
                ]

                answer = get_chat_response(
                    question=question,
                    guidelines_text=st.session_state.guidelines_text,
                    proposal_text=st.session_state.proposal_text,
                    review_result=st.session_state.review_result.model_dump_json(),
                    chat_history=history_for_chain[:-1]
                )

            # Display AI response
            with st.chat_message("assistant"):
                st.markdown(answer)

            # Save AI response
            save_chat_message(
                review_id=st.session_state.review_id,
                role="assistant",
                content=answer
            )

        except Exception as error:
            st.error(f"Chat error: {error}")