from enum import Enum


class EscalationLevel(str, Enum):
    NONE = "none"
    DISCUSSION_REQUIRED = "discussion_required"

