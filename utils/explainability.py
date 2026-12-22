import logging
import pandas as pd
import streamlit as st

from utils.config import FRIENDLY_NAMES, UNITS
from utils.model import load_model

logger = logging.getLogger("mindscreen")


@st.cache_resource(show_spinner=False)
def load_explainer():
    try:
        import shap
        from sklearn.preprocessing import OneHotEncoder

        model = load_model()
        preprocessor = model.named_steps["preprocessor"]
        rf_model = model.named_steps["random forest"]

        groups = []
        for _, trans, cols in preprocessor.transformers_:
            if trans in ("drop", "passthrough"):
                continue
            last = trans.steps[-1][1] if hasattr(trans, "steps") else trans
            if isinstance(last, OneHotEncoder):
                for col, cats in zip(cols, last.categories_):
                    groups.extend([col] * len(cats))
            else:
                groups.extend(cols)
        return shap.TreeExplainer(rf_model), preprocessor, groups
    except Exception as e:
        logger.warning("SHAP not available: %s", e)
        return None


def get_explanation(row: pd.DataFrame, top_n: int = 6) -> list[dict]:
    pack = load_explainer()
    if pack is None:
        return []
    explainer, preprocessor, groups = pack
    try:
        x = preprocessor.transform(row)
        if hasattr(x, "toarray"):
            x = x.toarray()
        values = explainer.shap_values(x)
        if isinstance(values, list):
            values = values[0]
        values = values[0]

        impact, first_col = {}, {}
        for v, col in zip(values, groups):
            name = FRIENDLY_NAMES.get(col, col.replace("_", " "))
            impact[name] = impact.get(name, 0) + float(v)
            first_col.setdefault(name, col)

        ranked = sorted(impact.items(), key=lambda kv: abs(kv[1]), reverse=True)[:top_n]
        out = []
        for name, imp in ranked:
            col = first_col[name]
            raw = row[col].iloc[0]
            value_text = f"{raw:g}" if isinstance(raw, (int, float)) else str(raw)
            value_text += UNITS.get(col, "")
            if abs(imp) < 0.05:
                msg = f"{name} ({value_text}) has very little effect on your score."
            elif imp > 0:
                msg = f"{name} ({value_text}) is helping your score."
            else:
                msg = f"{name} ({value_text}) is pulling your score down."
            out.append({
                "Factor": f"{name} ({value_text})",
                "Impact": round(imp, 2),
                "Effect": "Raises score" if imp >= 0 else "Lowers score",
                "message": msg,
            })
        return out
    except Exception as e:
        logger.warning("SHAP failed: %s", e)
        return []