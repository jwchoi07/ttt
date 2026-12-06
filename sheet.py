"""Google Sheet access through the Apps Script web app (URL in Streamlit Secrets)."""

import pandas as pd
import requests
import streamlit as st

USER_COLUMNS = ["username", "password", "nickname", "created_at", "last_login"]
LETTER_COLUMNS = ["nickname", "letter", "font", "paper", "color", "created_at"]


def _secrets():
    try:
        return st.secrets.get("sheet_url", ""), st.secrets.get("admin", {})
    except Exception:  # no secrets file at all
        return "", {}


SHEET_URL, ADMIN = _secrets()


def load(sheet: str = "users") -> pd.DataFrame:
    cols = USER_COLUMNS if sheet == "users" else LETTER_COLUMNS
    res = requests.get(SHEET_URL, params={"sheet": sheet}, timeout=15)
    res.raise_for_status()
    return pd.DataFrame(res.json(), columns=cols).fillna("").astype(str)


def send(payload: dict) -> dict:
    res = requests.post(SHEET_URL, json=payload, timeout=15)
    res.raise_for_status()
    return res.json()
