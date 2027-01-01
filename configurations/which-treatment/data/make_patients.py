"""Invented people only. Three sets, because each has its own job:

    cohort      people who got no new medicine. Teaches the risk
    trial one   people given an option by chance. Teaches what each option does
    trial two   another place, older people, higher risk. Used only to check the kit (proof.py)

world="differs": medicine B works well when marker K is high, and hardly at all when it is low.
world="same":    each medicine cuts everyone's risk by the same share.
Because we made these people, we know the right answer for each one, and the tests use it.

An outcome is (time, what happened): 1 it happened, 0 still fine when last seen, 2 died of something else first.
"""
import numpy as np

NAMES = ["age", "systolic blood pressure", "hemoglobin", "a past event", "marker K"]; END = 24.


def facts(r, n, older=0.):
    return np.column_stack([np.clip(r.normal(68 + older, 9, n), 40, 97), np.clip(r.normal(142, 18, n), 85, 225), np.clip(r.normal(13.4, 1.6, n), 7, 19), (r.random(n) < .3) * 1., np.clip(r.normal(100, 30, n), 5, 230)]).round(1)


def true_rates(X, arm, world="differs", higher=1.):
    """Chance per month of each thing, for each person on the option they got. This is the hidden truth."""
    age, bp, hb, past, k = X.T; kz = (k - 100) / 30; arm = np.asarray(arm)
    cut = np.where(arm == 1, np.log(.75), np.where(arm == 2, (np.log(.62) - .42 * kz) if world == "differs" else np.log(.62), 0.))
    event = higher * .010 * np.exp(.03 * (age - 68) + .012 * (bp - 142) + .7 * past + .2 * kz + cut)
    bleed = .0011 * np.exp(.04 * (age - 68) - .45 * (hb - 13.4) + np.where(arm == 1, np.log(1.5), np.where(arm == 2, np.log(2.6), 0.)))
    return {"a serious event": event, "a major bleed": bleed, "other death": .0030 * np.exp(.07 * (age - 68)), "a broken wrist": np.full(len(X), .002)}


def true_chance(X, arm, what, world="differs", higher=1., when=END):
    """The right answer: chance of `what` by `when`, allowing for people who die of something else first."""
    h = true_rates(np.atleast_2d(X), np.broadcast_to(arm, len(np.atleast_2d(X))), world, higher); a, d = h[what], h["other death"]; return a / (a + d) * (1 - np.exp(-(a + d) * when))


def people(n, seed, world="differs", trial=True, older=0., higher=1., leave=.006):
    r = np.random.default_rng(seed); X = facts(r, n, older); arm = r.integers(0, 3, n) if trial else np.zeros(n, int); h = true_rates(X, arm, world, higher)
    died = r.exponential(1 / h["other death"]); left = np.minimum(r.exponential(1 / leave, n), END); out = {}
    for what in ("a serious event", "a major bleed", "a broken wrist"):
        t = r.exponential(1 / h[what]); T = np.minimum(np.minimum(t, died), left); out[what] = (T, np.where(t <= np.minimum(died, left), 1, np.where(died <= left, 2, 0)))
    return {"X": X, "arm": arm, "outcomes": out, "group": np.where(r.random(n) < .4, "group one", "group two"), "where": "elsewhere" if older else "here"}


def cohort(n=4000, seed=11, world="differs"): return people(n, seed, world, trial=False)
def trial_one(n=6000, seed=12, world="differs"): return people(n, seed, world)
def trial_two(n=6000, seed=13, world="differs"): return people(n, seed, world, older=4., higher=1.25)


# Six people who show what the card does in different situations. facts -> answers to the safety questions.
EXAMPLES = {
    "K high, clear answer": ([71, 150, 14.0, 1, 150], {"allergy_a": False, "brain_bleed": False}),
    "K low, easy to bleed": ([78, 138, 11.2, 0, 62], {"allergy_a": False, "brain_bleed": False}),
    "Low risk": ([52, 118, 15.0, 0, 70], {"allergy_a": False, "brain_bleed": False}),
    "Safety rule": ([71, 150, 14.0, 1, 150], {"allergy_a": False, "brain_bleed": True}),
    "Question not answered": ([71, 150, 14.0, 1, 150], {"allergy_a": False}),
    "Wrong unit": ([71, 150, 140, 1, 150], {"allergy_a": False, "brain_bleed": False}),
}
