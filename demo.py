from dataclasses import dataclass
from enum import Enum
class State(str, Enum):
    POSSIBLE="possible"
    REVIEW="review"
    VERIFIED="verified"
    DELIVERED="delivered"
@dataclass(frozen=True)
class Case:
    identifier: str
    need: str
    consent: bool
@dataclass(frozen=True)
class Resource:
    kind: str
    verified: bool
    eligibility_checked: bool
def evaluate(case, resource):
    if case.need != resource.kind: return None
    if not case.consent or not resource.verified: return State.POSSIBLE
    if not resource.eligibility_checked: return State.REVIEW
    return State.VERIFIED
def record_delivery(state, evidence_id, independently_confirmed):
    if state != State.VERIFIED or not evidence_id or not independently_confirmed:
        raise ValueError("delivery is not confirmed")
    return State.DELIVERED
