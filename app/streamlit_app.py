from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="AEGIS TrustPath",
    page_icon="🛡️",
    layout="wide",
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

EXPLANATIONS_PATH = (
    PROJECT_ROOT
    / "outputs"
    / "explanations"
    / "case_explanations.csv"
)

DECISIONS_PATH = (
    PROJECT_ROOT
    / "outputs"
    / "reviews"
    / "analyst_decisions.csv"
)


@st.cache_data
def load_case_explanations() -> pd.DataFrame:
    if not EXPLANATIONS_PATH.exists():
        raise FileNotFoundError(
            f"Explanation file not found: {EXPLANATIONS_PATH}"
        )

    return pd.read_csv(EXPLANATIONS_PATH)


def append_review(
    event_id: str,
    analyst_decision: str,
    analyst_note: str,
) -> None:
    DECISIONS_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    new_review = pd.DataFrame(
        [
            {
                "event_id": event_id,
                "analyst_decision": analyst_decision,
                "analyst_note": analyst_note,
                "reviewed_at_utc": pd.Timestamp.utcnow(),
            }
        ]
    )

    if DECISIONS_PATH.exists():
        existing_reviews = pd.read_csv(
            DECISIONS_PATH
        )

        combined_reviews = pd.concat(
            [
                existing_reviews,
                new_review,
            ],
            ignore_index=True,
        )
    else:
        combined_reviews = new_review

    combined_reviews.to_csv(
        DECISIONS_PATH,
        index=False,
    )


st.title("🛡️ AEGIS TrustPath")
st.caption(
    "Explainable human-risk triage with model scoring, "
    "transparent rules, and human review."
)


try:
    explanations = load_case_explanations()
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()


with st.sidebar:
    st.header("Case selection")

    risk_filter = st.selectbox(
        "Filter by risk level",
        options=[
            "all",
            "low",
            "medium",
            "high",
        ],
    )

    case_type_filter = st.selectbox(
        "Filter by case type",
        options=[
            "all",
            "true_positive",
            "true_negative",
            "false_positive",
            "false_negative",
        ],
    )


filtered_cases = explanations.copy()

if risk_filter != "all":
    filtered_cases = filtered_cases[
        filtered_cases["risk_level"]
        == risk_filter
    ]

if case_type_filter != "all":
    filtered_cases = filtered_cases[
        filtered_cases["case_type"]
        == case_type_filter
    ]


if filtered_cases.empty:
    st.warning(
        "No cases match the selected filters."
    )
    st.stop()


selected_event_id = st.selectbox(
    "Select an event",
    options=filtered_cases[
        "event_id"
    ].tolist(),
)


selected_case = (
    filtered_cases[
        filtered_cases["event_id"]
        == selected_event_id
    ]
    .iloc[0]
)


st.subheader(
    f"Case review: {selected_event_id}"
)

metric_column_1, metric_column_2, metric_column_3, metric_column_4 = (
    st.columns(4)
)

metric_column_1.metric(
    "Human Risk Score",
    int(selected_case["human_risk_score"]),
)

metric_column_2.metric(
    "Risk Level",
    str(selected_case["risk_level"]).upper(),
)

metric_column_3.metric(
    "Model Probability",
    f"{selected_case['model_probability']:.1%}",
)

metric_column_4.metric(
    "Triggered Rules",
    int(selected_case["triggered_rule_count"]),
)


detail_column_1, detail_column_2 = st.columns(2)

with detail_column_1:
    st.markdown("### Decision context")

    st.write(
        {
            "User ID": selected_case["user_id"],
            "Case type": selected_case["case_type"],
            "Actual label": int(
                selected_case[
                    "actual_risk_label"
                ]
            ),
            "Rule score": int(
                selected_case["rule_score"]
            ),
            "Rule override": bool(
                selected_case["rule_override"]
            ),
        }
    )

with detail_column_2:
    st.markdown("### Recommended action")
    st.info(
        selected_case[
            "analyst_recommendation"
        ]
    )


st.markdown("### Why the system produced this result")

factor_column_1, factor_column_2 = st.columns(2)

with factor_column_1:
    st.markdown("#### Risk-increasing factors")
    st.write(
        selected_case[
            "risk_increasing_factors"
        ]
    )

with factor_column_2:
    st.markdown("#### Risk-reducing factors")
    st.write(
        selected_case[
            "risk_reducing_factors"
        ]
    )


if bool(selected_case["rule_override"]):
    st.warning(
        "This event was escalated by the transparent "
        "rule-override policy."
    )


st.markdown("### Human analyst decision")

analyst_decision = st.selectbox(
    "Final decision",
    options=[
        "Escalate",
        "Request verification",
        "Approve",
        "Reject",
        "Needs more information",
    ],
)

analyst_note = st.text_area(
    "Review note",
    placeholder=(
        "Document the reason for the decision, "
        "evidence reviewed, and follow-up action."
    ),
)

if st.button(
    "Save analyst decision",
    type="primary",
):
    append_review(
        event_id=selected_event_id,
        analyst_decision=analyst_decision,
        analyst_note=analyst_note,
    )

    st.success(
        "Analyst decision saved."
    )


st.markdown("---")

st.caption(
    "Prototype only. The system supports human review "
    "and should not make autonomous punitive decisions."
)