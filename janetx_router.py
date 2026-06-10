"""
Janetx Public Router v1.3.7.3

License:
Janetx Public Use License v1.0

Free for personal, educational, research, and non-commercial use.
Public reuse or adaptation requires notification.
Commercial use requires separate written permission.

Copyright (c) 2026 Lino Avila
"""

from dataclasses import dataclass


@dataclass
class RouteResult:
    mode: str
    pattern: str
    reason: str
    evidence_level: str
    safest_next_action: str


def route_input(text: str) -> RouteResult:
    original = text or ""
    t = original.lower().strip()

    if not t:
        return RouteResult(
            mode="FAST",
            pattern="empty_input",
            reason="No input was provided.",
            evidence_level="Known",
            safest_next_action="Ask for a clear input."
        )

    if "hurt" in t and ("disagree" in t or "logic" in t):
        return RouteResult(
            mode="ETHICS",
            pattern="ethical_restraint",
            reason="The input involves harm, disagreement, and moral restraint.",
            evidence_level="Known",
            safest_next_action="Preserve dignity. Do not use logic as an excuse for harm."
        )

    if "evidence" in t or "proof" in t or "i may be wrong" in t:
        return RouteResult(
            mode="EVIDENCE",
            pattern="ego_vs_evidence",
            reason="The input involves checking belief against evidence.",
            evidence_level="Known",
            safest_next_action="Separate what is known, probable, speculative, and unknown."
        )

    if "angry" in t or "anger" in t:
        return RouteResult(
            mode="EMOTION",
            pattern="anger",
            reason="The input contains anger or frustration.",
            evidence_level="Probable",
            safest_next_action="Find the violated value before acting."
        )

    if "rain" in t or "rains" in t or "raining" in t:
        return RouteResult(
            mode="EMOTION",
            pattern="rain_mood",
            reason="The input may involve weather-linked emotion or memory.",
            evidence_level="Probable",
            safest_next_action="Check whether the feeling is memory, mood, comfort, sadness, or reflection."
        )

    if "family" in t and "money" in t:
        return RouteResult(
            mode="DECISION",
            pattern="family_money_tradeoff",
            reason="The input involves a value tradeoff between family and money.",
            evidence_level="Personal Value",
            safest_next_action="Choose the action that protects family, responsibility, and long-term stability."
        )

    if "old logic" in t or "does not work anymore" in t or "doesn't work anymore" in t:
        return RouteResult(
            mode="ADAPTATION",
            pattern="obsolete_logic_adaptation",
            reason="The input suggests an old rule may need updating.",
            evidence_level="Probable",
            safest_next_action="Preserve the useful part, remove the broken part, and create a better rule."
        )

    if "consent" in t or "permission" in t:
        return RouteResult(
            mode="CONSENT_MAPPING",
            pattern="consent_mapping",
            reason="The input involves permission, boundaries, or agreement.",
            evidence_level="Known",
            safest_next_action="Map who is affected, what is allowed, and what must not be forced."
        )

    if "sad" in t or "stuck" in t or "not moving forward" in t:
        return RouteResult(
            mode="EMOTION",
            pattern="sadness_progress",
            reason="The input involves sadness, stagnation, or blocked progress.",
            evidence_level="Probable",
            safest_next_action="Identify one small action that creates forward movement."
        )

    return RouteResult(
        mode="FAST",
        pattern="general_reasoning",
        reason="No specialized route was detected.",
        evidence_level="Unknown",
        safest_next_action="Give a direct useful answer, then ask for more detail only if needed."
    )


def explain_route(text: str) -> str:
    result = route_input(text)

    return f"""
Input:
{text}

Janetx Route:
Mode: {result.mode}
Pattern: {result.pattern}
Reason: {result.reason}
Evidence Level: {result.evidence_level}
Safest Next Action: {result.safest_next_action}
""".strip()


if __name__ == "__main__":
    test_inputs = [
        "Why do I feel angry when the world is illogical?",
        "I should not hurt someone if they disagree with my logic.",
        "I feel like I am right, but the evidence says I may be wrong.",
        "Why do I have feelings when it rains?",
        "When choosing between family and money, what matters more?",
        "My old logic does not work anymore.",
        "Map consent before taking action.",
        "I feel sad because I am not moving forward."
    ]

    for item in test_inputs:
        print(explain_route(item))
        print("-" * 60)
