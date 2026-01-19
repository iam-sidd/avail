from datetime import timedelta

from avail.domain.confidence.decay import DecayProfile

DECAY_WINDOWS = {
    DecayProfile.FAST: {
        "aging_after": timedelta(days=2),
        "stale_after": timedelta(days=5),
    },
    DecayProfile.NORMAL: {
        "aging_after": timedelta(days=5),
        "stale_after": timedelta(days=21),
    },
    DecayProfile.SLOW: {
        "aging_after": timedelta(days=14),
        "stale_after": timedelta(days=45),
    },
}

