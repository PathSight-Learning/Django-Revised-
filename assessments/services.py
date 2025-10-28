from collections import defaultdict
from .constants import STAGE1_UNIFORM, PATH_SPECIFIC, ALL_PATHS, SUBFIELD_QUESTION_SETS

def _add_scores(total: dict, delta: dict):
    for k, v in delta.items():
        total[k] = total.get(k, 0) + int(v)
    return total

def score_stage1_uniform(form_data: dict) -> dict:
    """
    form_data: {qkey: selected_option_text or [multi...]}
    returns dict: {P1: int, P2: int, P3: int, P4: int}
    """
    scores = {p: 0 for p in ALL_PATHS}
    for q in STAGE1_UNIFORM:
        qkey = q["key"]
        picked = form_data.get(qkey)
        if not picked:
            continue

        if q["type"] == "single":
            for opt_text, deltas in q["options"]:
                if picked == opt_text:
                    _add_scores(scores, deltas)
                    break
        elif q["type"] == "multi_max2":
            for chosen in picked:
                for opt_text, deltas in q["options"]:
                    if chosen == opt_text:
                        _add_scores(scores, deltas)
                        break
    return scores

def pick_top_paths(scores: dict, top_n=2) -> list:
    return [p for p, _ in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))[:top_n]]

def score_path_specific(path: str, form_data: dict) -> dict:
    """
    returns {'subfield_label': score, ...} for the given path (Stage 1B refinement)
    """
    subtot = defaultdict(int)
    for q in PATH_SPECIFIC[path]:
        qkey = q["key"]
        picked = form_data.get(qkey)
        if not picked:
            continue
        for opt_text, deltas in q["options"]:
            if picked == opt_text:
                _add_scores(subtot, deltas)
                break
    return dict(subtot)

def choose_winning_path(stage1_scores: dict, refinements: dict) -> str:
    """
    refinements: {path_label: subfield_scores_dict}
    We add the sum of subfield totals for each refined path onto the base stage1 score
    to break ties and pick a winner.
    """
    augmented = stage1_scores.copy()
    for path, submap in refinements.items():
        augmented[path] = augmented.get(path, 0) + sum(submap.values())
    # pick best
    return max(augmented.items(), key=lambda kv: (kv[1], kv[0]))[0]

def score_stage2_subfields(path: str, form_data: dict) -> dict:
    """
    Same structure as path-specific (Stage 2 is subfield focus for only the winning path).
    """
    return score_path_specific(path, form_data)

def pick_winning_subfield(subscores: dict) -> str:
    if not subscores:
        return ""
    return max(subscores.items(), key=lambda kv: (kv[1], kv[0]))[0]
