"""The building blocks of an AI clinical decision support system. Start in decisions.py.

    decisions.py    five kinds of decision, each a ready-made mix of ingredients
    ingredients.py  layer 1: the seven ingredients (machine learning base)
    xai.py          layer 2: open a black box (explainable AI)
    trust.py        layer 2: test the explanation before anyone sees it
    translate.py    from what an engineer sees to what a doctor reads
    language.py     layer 3: plain words, checked against the numbers
    starter/        turns any decision into a running kit: python -m cdss new <id>
    model.py        the smallest complete example: one readable model, start to finish
"""
import warnings
import sklearn
warnings.filterwarnings("ignore", message="'C' was deprecated")   # scikit-learn 1.10 renames a setting we use. It works until 1.14, which pyproject.toml keeps out
from . import decisions, ingredients, translate, trust, xai
from .check import check_note
from .decisions import AnotherTest, Answer, HowMuchWhen, Rule, WhatIsWrong, WhereHowFast, WhichTreatment, guarded
from .explain import explain
from .ingredients import GettingWorse, HasItChanged, ReadTheRecord, RiskLater, RiskNow, SeeAndMeasure, WeighItTogether, choose_model
from .language import TERMS, answer_question, build_prompt, explain_term, write_checked, write_note
from .model import RiskModel
from .xai import Explainer
