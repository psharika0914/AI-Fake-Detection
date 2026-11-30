"""
TruthLens AI — AI-powered multi-modal Fake Detection Application.

Entry point for the Streamlit application. Registers every page, applies the
shared theme, initializes the SQLite database, and runs navigation.

Run with:
    streamlit run app.py
"""

import streamlit as st

# --- Shared setup --------------------------------------------------------
from utils.theme import apply_theme, PAGE_ICON
from utils.sample_data import APP_NAME, APP_VERSION
from database import init_db

# Page modules. Each module exposes a `render()` function.
from views import (
    home,
    fake_news,
    fake_image,
    deepfake_video,
    history,
    about,
)


def main() -> None:
    # `st.set_page_config` must be the first Streamlit command called.
    st.set_page_config(
        page_title=APP_NAME,
        page_icon=PAGE_ICON,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Initialize SQLite database
    try:
        init_db()
    except Exception as exc:  # noqa: BLE001
        st.warning(f"Could not initialize database: {exc}")

    # Inject custom CSS (blue + purple + white theme).
    apply_theme()

    # ---- Sidebar branding -------------------------------------------------
    with st.sidebar:
        st.markdown(
            f"""
            <div class="tl-brand">
                <div class="tl-brand-logo">{PAGE_ICON}</div>
                <div>
                    <div class="tl-brand-name">{APP_NAME}</div>
                    <div class="tl-brand-sub">Multi-modal Fake Detection</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(f"v{APP_VERSION} · AI-powered")

    # ---- Navigation -------------------------------------------------------
    pages = [
        st.Page(home.render, title="Home", icon="🏠", default=True, url_path="home"),
        st.Page(fake_news.render, title="Fake News Detection", icon="📰", url_path="fake-news"),
        st.Page(fake_image.render, title="Fake Image Detection", icon="🖼️", url_path="fake-image"),
        st.Page(deepfake_video.render, title="Deepfake Video Detection", icon="🎬", url_path="deepfake-video"),
        st.Page(history.render, title="Analysis History", icon="🕘", url_path="history"),
        st.Page(about.render, title="About", icon="ℹ️", url_path="about"),
    ]

    nav = st.navigation(pages, position="sidebar")
    nav.run()

    # ---- Sidebar footer ---------------------------------------------------
    with st.sidebar:
        st.divider()
        st.markdown(
            f"<small class='tl-muted'>{APP_NAME} · AI-powered<br/>"
            "Text · Image · Video detection + SQLite history.</small>",
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    main()
