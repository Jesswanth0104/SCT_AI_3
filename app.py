
import json
import tempfile
from pathlib import Path

import streamlit as st
from PIL import Image, UnidentifiedImageError

from services.extraction import extract_and_validate_invoice
from services.validation import validate_document_image


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DocuMind AI | Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 5%, #21133d 0%, transparent 30%),
        radial-gradient(circle at 90% 90%, #102a40 0%, transparent 30%),
        #090b14;
    color: #edf0ff;
}

[data-testid="stSidebar"] {
    background: #101321;
    border-right: 1px solid #292c45;
}

[data-testid="stSidebar"] h2 {
    color: #b9a4ff;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #f4f2ff;
    margin-bottom: 4px;
}

.gradient-text {
    background: linear-gradient(90deg, #a78bfa, #22d3ee);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #929bb5;
    font-size: 14px;
    margin-bottom: 28px;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #e8eaff;
    margin-top: 22px;
    margin-bottom: 14px;
}

.metric-card {
    background: linear-gradient(145deg, #171b30, #111526);
    border: 1px solid #303654;
    border-radius: 13px;
    padding: 18px;
    min-height: 105px;
}

.metric-label {
    color: #929bb5;
    font-size: 12px;
    margin-bottom: 10px;
}

.metric-value {
    color: #f4f2ff;
    font-size: 23px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

.panel {
    background: #121729;
    border: 1px solid #303654;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
}

.status-good {
    color: #4ade80;
    font-weight: 700;
}

.status-bad {
    color: #fb7185;
    font-weight: 700;
}

.small-muted {
    color: #929bb5;
    font-size: 12px;
}

div[data-testid="stFileUploader"] {
    background: #13182b;
    border: 1px dashed #7770c9;
    border-radius: 14px;
    padding: 12px;
}

.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    min-height: 45px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border: 1px solid #a78bfa;
    color: white;
    box-shadow: 0 0 18px #7c3aed55;
}

.stDownloadButton > button {
    background: #172b3e;
    color: #67e8f9;
    border: 1px solid #287b91;
    border-radius: 9px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: #171b30;
    border: 1px solid #303654;
    border-radius: 12px;
    padding: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #a5aec8;
}

div[data-testid="stMetricValue"] {
    color: #f4f2ff;
}

hr {
    border-color: #303654;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 📄 DocuMind AI")

    st.markdown(
        "<p class='small-muted'>MULTIMODAL DOCUMENT INTELLIGENCE</p>",
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🔹 Document Extraction")
    st.markdown("🔹 AI Validation")
    st.markdown("🔹 Structured JSON")

    st.divider()

    st.markdown("### Technology Stack")

    st.markdown("""
    - 🧠 Google Gemini AI
    - 🐍 Python
    - 📋 Pydantic
    - 👁️ Pillow
    - ⚡ Streamlit
    """)

    st.divider()

    st.markdown(
        "<p class='small-muted'>DOCUMIND AI · SKILLCRAFT TASK 3</p>",
        unsafe_allow_html=True
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="main-title">
        Document <span class="gradient-text">Intelligence</span>
    </div>
    <div class="subtitle">
        Extract. Understand. Validate. Structure.
        <br>
        AI-powered document processing using multimodal intelligence.
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# DOCUMENT UPLOAD
# --------------------------------------------------

st.markdown(
    "<div class='section-title'>01 / Upload Document</div>",
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose an invoice or document image",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG and PNG"
)


# Reset previous results when a different file is uploaded
if uploaded_file:

    current_file = (
        uploaded_file.name,
        uploaded_file.size
    )

    if st.session_state.get("current_file") != current_file:
        st.session_state.pop("result", None)
        st.session_state["current_file"] = current_file


if uploaded_file:

    try:
        image = Image.open(uploaded_file)
        image.verify()

        uploaded_file.seek(0)
        image = Image.open(uploaded_file)

        st.markdown(
            "<div class='section-title'>02 / Document Preview</div>",
            unsafe_allow_html=True
        )

        preview_col, info_col = st.columns([1.2, 1])

        with preview_col:
            st.image(
                image,
                caption=uploaded_file.name,
                use_container_width=True
            )

        with info_col:

            st.markdown("<div class='panel'>", unsafe_allow_html=True)

            st.markdown("### 📁 File Information")

            st.write(f"**Filename:** {uploaded_file.name}")
            st.write(f"**Format:** {image.format}")
            st.write(f"**Dimensions:** {image.width} × {image.height}")
            st.write(f"**File size:** {uploaded_file.size / 1024:.1f} KB")

            st.markdown(
                "<p class='small-muted'>"
                "Document quality will be checked before AI extraction."
                "</p>",
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

    except (UnidentifiedImageError, OSError, ValueError):
        st.error("Invalid or corrupted image. Please upload a valid image.")
        st.stop()


    # --------------------------------------------------
    # ANALYZE DOCUMENT
    # --------------------------------------------------

    if st.button(
        "⚡ ANALYZE DOCUMENT",
        type="primary",
        use_container_width=True
    ):

        st.session_state.pop("result", None)
        temp_path = None

        try:

            suffix = Path(uploaded_file.name).suffix.lower()

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name


            # Quality validation
            with st.spinner("🔍 Checking document quality..."):

                quality_result = validate_document_image(temp_path)


            if not quality_result["valid"]:

                st.error("Document quality check failed.")

                st.markdown(
                    "<div class='section-title'>Quality Check Report</div>",
                    unsafe_allow_html=True
                )

                for issue in quality_result["issues"]:
                    st.warning(issue)

                st.info(
                    "Please upload a clearer, higher-quality document."
                )

            else:

                st.success("Document quality check passed!")

                # Gemini extraction
                with st.spinner(
                    "🧠 Gemini AI is analyzing your document..."
                ):

                    result = extract_and_validate_invoice(temp_path)

                st.session_state["result"] = result

                st.success("Document successfully analyzed!")


        except Exception as error:

            st.error(f"Analysis failed: {error}")

        finally:

            if temp_path and Path(temp_path).exists():
                Path(temp_path).unlink()


# --------------------------------------------------
# EXTRACTION RESULTS
# --------------------------------------------------

if "result" in st.session_state:

    result = st.session_state["result"]
    invoice = result["invoice"]
    validation = result["validation"]

    st.divider()

    st.markdown(
        "<div class='section-title'>03 / Extraction Overview</div>",
        unsafe_allow_html=True
    )

    # Summary cards

    cards = [
        ("VENDOR", invoice["vendor_name"]["value"]),
        ("INVOICE NUMBER", invoice["invoice_number"]["value"]),
        ("INVOICE DATE", invoice["invoice_date"]["value"]),
        ("CURRENCY", invoice["currency"]["value"]),
    ]

    card_columns = st.columns(4)

    for column, (label, value) in zip(card_columns, cards):

        with column:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value or "Not detected"}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


    # Confidence scores

    st.markdown(
        "<div class='section-title'>04 / AI Confidence Analysis</div>",
        unsafe_allow_html=True
    )

    confidence_fields = [
        ("Vendor Name", invoice["vendor_name"]),
        ("Invoice Number", invoice["invoice_number"]),
        ("Invoice Date", invoice["invoice_date"]),
        ("Customer Name", invoice["customer_name"]),
        ("Currency", invoice["currency"]),
    ]

    confidence_columns = st.columns(3)

    for index, (label, field) in enumerate(confidence_fields):

        with confidence_columns[index % 3]:

            confidence = field["confidence"]

            st.markdown(f"**{label}**")
            st.progress(confidence)

            st.caption(f"Confidence score: {confidence:.0%}")

            if field["needs_review"]:
                st.warning("Manual review required")
            else:
                st.caption("✓ No review flag")


    # Line items

    st.markdown(
        "<div class='section-title'>05 / Extracted Line Items</div>",
        unsafe_allow_html=True
    )

    line_items = []

    for item in invoice["line_items"]:

        line_items.append({
            "Description": item["description"]["value"],
            "Quantity": item["quantity"],
            "Unit Price": item["unit_price"],
            "Total": item["total"],
            "Confidence": f"{item['description']['confidence']:.0%}",
            "Review Required": item["description"]["needs_review"]
        })

    if line_items:

        st.dataframe(
            line_items,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No line items were detected.")


    # Financial summary

    st.markdown(
        "<div class='section-title'>06 / Financial Summary</div>",
        unsafe_allow_html=True
    )

    currency = invoice["currency"]["value"] or ""

    financial_columns = st.columns(3)

    financial_values = [
        ("Subtotal", invoice["subtotal"]),
        ("Tax Amount", invoice["tax_amount"]),
        ("Grand Total", invoice["grand_total"])
    ]

    for column, (label, value) in zip(
        financial_columns,
        financial_values
    ):

        with column:

            display_value = (
                f"{currency} {value:,.2f}"
                if value is not None
                else "Not detected"
            )

            st.metric(label, display_value)


    # Validation report

    st.markdown(
        "<div class='section-title'>07 / Validation Report</div>",
        unsafe_allow_html=True
    )

    validation_col1, validation_col2 = st.columns(2)

    with validation_col1:

        st.markdown("<div class='panel'>", unsafe_allow_html=True)

        st.markdown("### Schema Validation")

        if validation["schema_valid"]:
            st.success("✓ Pydantic schema validation passed.")
        else:
            st.error("Schema validation failed.")

        if validation["low_confidence_fields"]:
            st.warning(
                "Fields requiring review: "
                + ", ".join(validation["low_confidence_fields"])
            )
        else:
            st.success("✓ No low-confidence fields detected.")

        st.markdown("</div>", unsafe_allow_html=True)


    with validation_col2:

        st.markdown("<div class='panel'>", unsafe_allow_html=True)

        st.markdown("### Arithmetic Validation")

        if validation["arithmetic_warning"]:

            st.error("⚠ Invoice total mismatch detected.")

            st.write(
                f"Calculated: {validation['calculated_total']}"
            )

            st.write(
                f"Extracted: {validation['extracted_total']}"
            )

        else:

            st.success("✓ Invoice arithmetic check passed.")

        st.markdown("</div>", unsafe_allow_html=True)


    # JSON output

    st.markdown(
        "<div class='section-title'>08 / Structured JSON Output</div>",
        unsafe_allow_html=True
    )

    json_data = json.dumps(result, indent=4)

    download_col, preview_col = st.columns([1, 1])

    with download_col:

        st.download_button(
            label="⬇ Download Validated JSON",
            data=json_data,
            file_name="invoice_result.json",
            mime="application/json",
            use_container_width=True
        )

    with preview_col:

        st.metric(
            "Extracted Line Items",
            len(invoice["line_items"])
        )

    with st.expander("View Complete JSON Output"):

        st.json(result)


# --------------------------------------------------
# EMPTY STATE
# --------------------------------------------------

else:

    st.markdown(
        """
        <div class="panel">
            <h3>✨ Ready for Intelligent Document Processing?</h3>
            <p class="small-muted">
                Upload an invoice image to begin AI-powered extraction,
                confidence analysis and structured data validation.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#747e9b; font-size:12px;">
        DOCUMIND AI · MULTIMODAL VISUAL INTELLIGENCE
        <br>
        Powered by Gemini AI · Python · Pydantic · Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
