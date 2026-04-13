import json
import os
import re
from difflib import get_close_matches

import streamlit as st

APP_TITLE = "Certificate Download Portal"
CERT_FOLDER = "Pathalogy Certificates"
DATA_FILE = "data.json"
LOGO_FILE = "assets/image.png"
HEADER_TITLE = "Mastering Gynecologic Pathology: From Basics to Breakthroughs"
HEADER_SUBTITLE = "BGS MCH Medical College and Hospital • Department of Pathology"


def normalize_name(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9\s]", " ", value)
    value = re.sub(r"\bdr\b", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def load_name_map() -> dict:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        raw_map = json.load(file)

    normalized_map = {}
    display_map = {}

    for original_name, file_name in raw_map.items():
        key = normalize_name(original_name)
        normalized_map[key] = file_name
        display_map[key] = original_name.title()

    return normalized_map, display_map


def find_certificate(user_input: str, name_map: dict) -> str | None:
    normalized_input = normalize_name(user_input)
    if not normalized_input:
        return None

    if normalized_input in name_map:
        return normalized_input

    matches = get_close_matches(normalized_input, list(name_map.keys()), n=1, cutoff=0.75)
    if matches:
        return matches[0]

    return None


def inject_mobile_styles() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background: #f6f7fb;
        }
        header[data-testid="stHeader"] {
            display: none;
        }
        div[data-testid="stDecoration"] {
            display: none;
        }
        #MainMenu {
            visibility: hidden;
        }
        footer {
            visibility: hidden;
        }
        .block-container {
            max-width: 720px;
            padding-top: 2rem;
            padding-bottom: 2rem;
            padding-left: 1rem;
            padding-right: 1rem;
            border-radius: 20px;
            padding: 1.5rem;
            background: #ffffff;
            border: 1px solid #e7e9f0;
            box-shadow: 0 8px 24px rgba(20, 28, 45, 0.06);
        }
        .header-card {
            text-align: center;
            margin-bottom: 1rem;
        }
        .header-logo {
            max-width: 64px;
            width: 64px;
            height: auto;
            margin: 0 auto 0.6rem auto;
            display: block;
            border-radius: 12px;
        }
        .header-title {
            font-size: clamp(1.35rem, 3.4vw, 2rem);
            line-height: 1.2;
            font-weight: 700;
            color: #2c3140;
            margin-bottom: 0.4rem;
            letter-spacing: -0.02em;
        }
        .header-subtitle {
            font-size: 0.98rem;
            color: #687081;
            margin-bottom: 0;
        }
        .intro-copy {
            text-align: center;
            color: #5f6777;
            margin-bottom: 1.25rem;
            font-size: 0.98rem;
        }
        div[data-testid="stForm"] {
            padding: 0;
        }
        div[data-testid="stTextInput"] {
            margin-bottom: 0.9rem;
        }
        div[data-testid="stTextInput"] label p {
            font-weight: 600;
            color: #394150;
        }
        div[data-testid="stTextInput"] input {
            font-size: 1rem;
            min-height: 3rem;
            border-radius: 12px;
            border: 1px solid #d8ddea;
            background: #ffffff;
            color: #1f2937 !important;
            -webkit-text-fill-color: #1f2937 !important;
            caret-color: #1f2937 !important;
            opacity: 1 !important;
        }
        div[data-testid="stTextInput"] input::placeholder {
            color: #8a94a6 !important;
            -webkit-text-fill-color: #8a94a6 !important;
            opacity: 1 !important;
        }
        div[data-testid="stTextInput"] input:focus {
            border: 1px solid #2f6fed !important;
            box-shadow: 0 0 0 1px #2f6fed !important;
        }
        div[data-testid="stFormSubmitButton"] button,
        div[data-testid="stDownloadButton"] button {
            width: 100%;
            min-height: 2.9rem;
            border-radius: 12px;
            font-weight: 600;
            border: none;
            box-shadow: none;
        }
        div[data-testid="stFormSubmitButton"] button {
            background: #2f6fed;
            color: #ffffff;
        }
        div[data-testid="stFormSubmitButton"] button:hover {
            background: #245dd0;
            color: #ffffff;
        }
        div[data-testid="stDownloadButton"] button {
            background: #2c3140;
            color: #ffffff;
        }
        .result-panel {
            background: #ffffff;
            border: 1px solid #e7e9f0;
            border-radius: 16px;
            padding: 1rem;
            margin-top: 1rem;
        }
        .result-title {
            font-size: 1rem;
            font-weight: 700;
            color: #2c3140;
            margin-bottom: 0.75rem;
        }
        div[data-testid="stImage"] img {
            border-radius: 12px;
        }
        div[data-testid="stAlert"] {
            border-radius: 12px;
        }
        label[data-testid="stWidgetLabel"] {
            color: #394150 !important;
            opacity: 1 !important;
        }
        @media (max-width: 640px) {
            .block-container {
                padding-left: 0.8rem;
                padding-right: 0.8rem;
                padding-top: 1.2rem;
            }
            .app-shell {
                padding: 1rem;
                border-radius: 16px;
            }
            .header-logo {
                max-width: 56px;
                width: 56px;
            }
            .header-title {
                font-size: 1.3rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    logo_markup = ""
    if os.path.exists(LOGO_FILE):
        logo_markup = f'<img src="data:image/png;base64,{image_to_base64(LOGO_FILE)}" class="header-logo" alt="Pathology event logo">'

    st.markdown(
        f"""
        <div class="header-card">
            {logo_markup}
            <div class="header-title">{HEADER_TITLE}</div>
            <p class="header-subtitle">{HEADER_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def image_to_base64(image_path: str) -> str:
    import base64

    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


st.set_page_config(page_title=APP_TITLE, page_icon="🎓", layout="centered")
inject_mobile_styles()
render_header()
st.markdown(
    '<p class="intro-copy">Type your full name exactly as registered to preview and download your certificate.</p>',
    unsafe_allow_html=True,
)

if not os.path.exists(DATA_FILE):
    st.error("The certificate data file is missing.")
    st.stop()

if not os.path.isdir(CERT_FOLDER):
    st.error("The certificate image folder is missing.")
    st.stop()

name_map, display_map = load_name_map()

with st.form("certificate_form"):
    user_input = st.text_input("Full name", placeholder="Type your name here")
    submitted = st.form_submit_button("Find Certificate")

if submitted:
    match = find_certificate(user_input, name_map)

    if not user_input.strip():
        st.warning("Please enter your name.")
    elif not match:
        st.error("Certificate not found. Please check the spelling and try again.")
    else:
        file_name = name_map[match]
        file_path = os.path.join(CERT_FOLDER, file_name)

        if not os.path.exists(file_path):
            st.error("The certificate file exists in the data, but the image is missing.")
        else:
            st.success(f"Certificate found for {display_map[match]}")
            st.markdown(
                '<div class="result-panel"><div class="result-title">Certificate Preview</div>',
                unsafe_allow_html=True,
            )
            st.image(file_path, use_container_width=True)

            with open(file_path, "rb") as file:
                st.download_button(
                    label="Download Certificate",
                    data=file,
                    file_name=f"{match.replace(' ', '_')}_certificate.jpg",
                    mime="image/jpeg",
                )
            st.markdown("</div>", unsafe_allow_html=True)
