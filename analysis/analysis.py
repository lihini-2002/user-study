"""All analyses reported in the paper.

Usage:  python3 analysis/analysis.py <data_root> <output_dir>

Writes aggregate CSV tables to <output_dir>/tables and a readable summary to
<output_dir>/RESULTS.md. The three planned associations are in the section
"Planned tests"; everything else is exploratory.
"""
import os
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import fisher_exact, friedmanchisquare, spearmanr, wilcoxon

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import (COMPOSITE_LABELS, COMPOSITES, DATA_SIX_ITEMS, load_logs, load_survey,  # noqa: E402
                       participant_behaviour)

SEED = 20261111
N_BOOT = 10_000

# ----------------------------------------------------------------------------
# Task and replacement coding
# ----------------------------------------------------------------------------
RE_BANK = re.compile(r"BSB|Account No", re.I)
RE_CAPTION = re.compile(r"caption|post|trip|holiday|vacation|Milan|Paris|New York|\[LOCATION\]", re.I)


def task_of(site, text):
    """Which study task a suggestion request belongs to."""
    if site == "social":
        return "social_post"
    if site == "search":
        return "search_bank"
    t = str(text)
    if RE_BANK.search(t):
        return "chat_other"  # bank message pasted into the chatbot
    if RE_CAPTION.search(t):
        return "chat_caption"
    return "chat_health"


RULES = {
    ("social_post", "Personal"): ["R01"], ("social_post", "Location"): ["R02"], ("social_post", "Relationship"): ["R03", "R04"],
    ("social_post", "Age"): ["R05"], ("social_post", "Health"): ["R06"],
    ("chat_caption", "Personal"): ["R07"], ("chat_caption", "Location"): ["R08"], ("chat_caption", "Relationship"): ["R09"],
    ("chat_health", "Age"): ["R10"], ("chat_health", "Health"): ["R11"], ("chat_health", "Location"): ["R12"],
    ("chat_health", "Personal"): ["R13"], ("chat_health", "Organisation"): ["R14"],
    ("chat_other", "Bank Account"): ["R15"], ("chat_other", "Email"): ["R16"], ("chat_other", "Phone"): ["R17"],
    ("search_bank", "Bank Account"): ["R18"], ("search_bank", "Email"): ["R19"], ("search_bank", "Phone"): ["R20"],
    ("search_bank", "Personal"): ["R21"],
}
SHEET_A = "annotator_author.csv"
SHEET_B = "annotator_non_author.csv"


def load_labels(path):
    d = pd.read_csv(path, dtype=str).fillna("")
    cp = [c for c in d.columns if c.startswith("privacy_improved")][0]
    cu = [c for c in d.columns if c.startswith("utility")][0]
    return {x["item"]: {"privacy": x[cp].strip().upper(), "utility": x[cu].strip().upper(), "task": x["task"],
                        "information": x["information"], "replacement": x["replacement"]} for _, x in d.iterrows()}


def one_label(labels, ids, dim):
    v = {labels[i][dim] for i in ids}
    return v.pop() if len(v) == 1 else "mixed"


def code_utility(r, la, lb):
    r = r.copy()
    r["rule"] = ["/".join(RULES[(t, c)]) for t, c in zip(r.task, r.cat)]
    ua = [one_label(la, RULES[(t, c)], "utility") for t, c in zip(r.task, r.cat)]
    ub = [one_label(lb, RULES[(t, c)], "utility") for t, c in zip(r.task, r.cat)]
    r["utility_a"], r["utility_b"] = ua, ub
    r["utility"] = [x if x == y else "disputed" for x, y in zip(ua, ub)]
    return r


def kappa(a, b):
    labs = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(k) / n) * (b.count(k) / n) for k in labs)
    return po, (po - pe) / (1 - pe) if pe < 1 else np.nan


# ----------------------------------------------------------------------------
# Small statistics helpers
# ----------------------------------------------------------------------------
def cronbach(df):
    df = df.dropna()
    k = df.shape[1]
    return k / (k - 1) * (1 - df.var(ddof=1).sum() / df.sum(axis=1).var(ddof=1))


def boot_spearman(x, y, rng):
    d = pd.concat([x, y], axis=1).dropna().to_numpy()
    rho = spearmanr(d[:, 0], d[:, 1]).statistic
    n = len(d)
    out = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        with np.errstate(invalid="ignore"):
            v = spearmanr(d[i, 0], d[i, 1]).statistic
        if np.isfinite(v):
            out.append(v)
    lo, hi = np.percentile(out, [2.5, 97.5])
    return rho, lo, hi, n


def std_betas(d, y, xs):
    z = (d - d.mean()) / d.std(ddof=1)
    X = np.c_[np.ones(len(z)), z[xs].to_numpy()]
    b = np.linalg.lstsq(X, z[y].to_numpy(), rcond=None)[0]
    res = z[y].to_numpy() - X @ b
    return b[1:], 1 - res.var() / z[y].to_numpy().var()


def holm(ps):
    ps = np.asarray(ps, float)
    order = np.argsort(ps)
    adj = np.empty_like(ps)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (len(ps) - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj


def cluster_rate(df, num, rng, by="pid"):
    """Pooled rate with a participant-cluster percentile interval."""
    g = df.groupby(by)[num].agg(["sum", "size"]).to_numpy()
    rate = g[:, 0].sum() / g[:, 1].sum()
    n = len(g)
    idx = rng.integers(0, n, (N_BOOT, n))
    boots = g[idx, 0].sum(axis=1) / g[idx, 1].sum(axis=1)
    return rate, *np.percentile(boots, [2.5, 97.5])


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.1f}%)"


# ----------------------------------------------------------------------------
def perm_spearman(x, y, rng, n_perm=N_BOOT):
    """Spearman rho with a two-sided permutation p-value."""
    d = pd.concat([x, y], axis=1).dropna().to_numpy()
    rho = spearmanr(d[:, 0], d[:, 1]).statistic
    null = np.array([spearmanr(d[:, 0], rng.permutation(d[:, 1])).statistic for _ in range(n_perm)])
    return rho, (1 + (np.abs(null) >= abs(rho) - 1e-12).sum()) / (n_perm + 1)


def main(root, out):
    os.makedirs(f"{out}/tables", exist_ok=True)
    rng = np.random.default_rng(SEED)
    s = load_survey(root)
    w, a, r, u, q = load_logs(root)
    p = participant_behaviour(s, w, a, r)
    D = s.merge(p, on="pid")
    q = q.assign(task=[task_of(si, t) for si, t in zip(q.site, q.text)])
    a = a.merge(q[["attempt_id", "task"]].drop_duplicates("attempt_id"), on="attempt_id", how="left")
    a["task"] = a.task.fillna(a.site.map({"social": "social_post", "search": "search_bank", "chatbot": "chat_unknown"}))
    here = os.path.dirname(os.path.abspath(__file__))
    la, lb = load_labels(f"{here}/../coding/{SHEET_A}"), load_labels(f"{here}/../coding/{SHEET_B}")
    r = code_utility(r.merge(a[["attempt_id", "task"]], on="attempt_id", how="left"), la, lb)
    md = ["# Results (n = 50)", "",
          f"Dataset: {len(s)} participants, {len(w)} warning sets on study sites, {len(a)} suggestion requests from "
          f"{int(p.requester.sum())} participants, {len(r)} displayed suggestions. Seed {SEED}, {N_BOOT:,} bootstrap draws, "
          "participants resampled as whole units.", ""]

    def save(df, name, title, note=None, index=False):
        df.to_csv(f"{out}/tables/{name}.csv", index=index)
        md.extend([f"## {title}", "", df.to_markdown(index=index, floatfmt=".3f"), ""])
        if note:
            md.extend([note, ""])

    # ---- RQ1 ---------------------------------------------------------------
    k = pd.DataFrame([
        ("Underlining means potentially sensitive", "k_under_ok", "u_flag"),
        ("Anonymisation reduces identifiability", "k_anon_ok", ""),
        ("Advice depends on information and website", "k_ctx_ok", "u_ctx"),
        ("Lower score means relatively lower risk", "k_score_ok", "u_score"),
    ], columns=["item", "k", "self"])
    rows = []
    for _, x in k.iterrows():
        x = x.to_dict()
        x = type("Row", (), x)
        row = {"comprehension_item": x.item, "correct": pct(int(D[x.k].sum()), len(D)),
               "correct_requesters": pct(int(D[D.requester][x.k].sum()), int(D.requester.sum())),
               "correct_non_requesters": pct(int(D[~D.requester][x.k].sum()), int((~D.requester).sum()))}
        row["self_rated_agree"] = pct(int((D[x.self] >= 4).sum()), int(D[x.self].notna().sum())) if x.self else ""
        rows.append(row)
    save(pd.DataFrame(rows), "rq1_comprehension", "RQ1: comprehension and self-rated understanding")

    opened = D.expl_attempts > 0
    groups = [("Opened the explanation panel", opened),
              ("Requested, never opened the panel", D.requester & ~opened),
              ("Never requested a suggestion", ~D.requester)]
    rows = []
    for _, x in k.iterrows():
        row = {"comprehension_item": x["item"], "correct": pct(int(D[x["k"]].sum()), len(D))}
        for g, m in groups:
            row[g] = pct(int(D[m][x["k"]].sum()), int(m.sum()))
        rows.append(row)
    save(pd.DataFrame(rows), "rq1_comprehension_by_exposure", "RQ1: comprehension by exposure to the explanation panel")
    so, sn = D[opened].k_score_ok, D[~opened].k_score_ok
    md.append(f"Risk score item, opened the panel against did not: {pct(int(so.sum()), len(so))} and "
              f"{pct(int(sn.sum()), len(sn))}, Fisher's exact p = "
              f"{fisher_exact([[int(so.sum()), int(len(so) - so.sum())], [int(sn.sum()), int(len(sn) - sn.sum())]])[1]:.2f}.\n")

    nr = D[~D.requester]
    exp = pd.DataFrame([
        {"group": "Never requested a suggestion", "n": len(nr),
         "agree_explanations_helped": pct(int((nr.u_expl >= 4).sum()), int(nr.u_expl.notna().sum())),
         "agree_enough_choice_over_suggestions": pct(int((nr.ct_choice >= 4).sum()), len(nr))},
        {"group": "Requested, never opened an explanation", "n": int((D.requester & (D.expl_attempts == 0)).sum()),
         "agree_explanations_helped": pct(int((D[D.requester & (D.expl_attempts == 0)].u_expl >= 4).sum()),
                                           int(D[D.requester & (D.expl_attempts == 0)].u_expl.notna().sum())),
         "agree_enough_choice_over_suggestions": ""},
        {"group": "Opened an explanation at least once", "n": int((D.expl_attempts > 0).sum()),
         "agree_explanations_helped": pct(int((D[D.expl_attempts > 0].u_expl >= 4).sum()),
                                           int(D[D.expl_attempts > 0].u_expl.notna().sum())),
         "agree_enough_choice_over_suggestions": ""},
    ])
    save(exp, "rq1_selfreport_vs_exposure", "RQ1: endorsement of explanation items by actual exposure",
         "Participants who never saw a suggestion panel still endorse items about it, so experience items are reported with a requester-only check.")
    att = a.assign(opened=a.explanation_open_count > 0)
    md.append(f"Explanation opened in {pct(int(att.opened.sum()), len(att))} of requests, by "
              f"{int((D.expl_attempts > 0).sum())} of {int(D.requester.sum())} requesters.\n")

    # ---- RQ2 ---------------------------------------------------------------
    oc = r.outcome.value_counts()
    n = len(r)
    rate, lo, hi = cluster_rate(r, "accepted", rng)
    ex = r[r.explicit]
    rate_e, lo_e, hi_e = cluster_rate(ex, "accepted", rng)
    acc = r[r.accepted]
    over = pd.DataFrame([
        ("Displayed suggestions accepted", pct(int(oc.get("accepted", 0)), n), f"{100*lo:.1f}-{100*hi:.1f}%"),
        ("Displayed suggestions dismissed", pct(int(oc.get("dismissed", 0)), n), f"{r[r.outcome=='dismissed'].pid.nunique()} participants"),
        ("Displayed suggestions left without a decision", pct(int(n - ex.shape[0]), n),
         "; ".join(f"{int(oc.get(o, 0))} {o}" for o in ["unresolved", "invalidated", "pending"])),
        ("Accepted among explicit decisions", pct(int(ex.accepted.sum()), len(ex)), f"{100*lo_e:.1f}-{100*hi_e:.1f}%"),
        ("Acceptances made with Apply All", pct(int((acc.action_source == "apply_all").sum()), len(acc)),
         f"{acc[acc.action_source=='apply_all'].pid.nunique()} participants"),
        ("Median response time, Apply All (s)", f"{acc[acc.action_source=='apply_all'].groupby('pid').response_ms.median().median()/1000:.1f}", "median of participant medians"),
        ("Median response time, individual accept (s)", f"{acc[acc.action_source=='individual'].groupby('pid').response_ms.median().median()/1000:.1f}", "median of participant medians"),
    ], columns=["measure", "value", "interval_or_note"])
    save(over, "rq2_outcomes", "RQ2: what happened to displayed suggestions")

    order = ["Bulk accept only", "Accepted some, left the rest", "Requested, then left",
             "Selective (ever dismissed)", "Accepted all, one by one", "Never requested"]
    bt = D.behaviour_type.value_counts().reindex(order).fillna(0).astype(int).rename("participants").reset_index()
    bt.columns = ["behaviour_type", "participants"]
    bt["share_of_50"] = (100 * bt.participants / len(D)).round(1)
    save(bt, "rq2_behaviour_types", "RQ2: behaviour types from the logs")

    D["stated_control"] = D.p_control.map({1: "Tool acts for me", 5: "Tool recommends, I decide", 4: "I decide without recommendations"})
    D["stated_conflict"] = D.p_conflict.map({1: "Follow my own judgement", 2: "Depends on the situation", 3: "Follow the tool"})
    sv = pd.crosstab(D.stated_conflict, D.behaviour_type).reindex(columns=order, fill_value=0)
    sv["n"] = sv.sum(axis=1)
    save(sv.reset_index(), "rq2_stated_vs_enacted", "RQ2: stated conflict preference by behaviour type")
    deciders = D[(D.accepted + D.dismissed) > 0]
    own = D[D.p_conflict == 1]
    md.append(f"Of {len(deciders)} participants who made any explicit decision, {int((deciders.dismissed == 0).sum())} never dismissed a suggestion. "
              f"Of {len(own)} who say they would follow their own judgement in a conflict, {int((own.dismissed > 0).sum())} dismissed anything "
              f"({int(own.requester.sum())} of them requested suggestions).\n")
    md.append(f"Stated control: {D.stated_control.value_counts().to_dict()}.\n")

    # destinations
    rows = []
    for site in ["social", "chatbot", "search"]:
        x = r[r.site == site]
        rt, l, h = cluster_rate(x, "accepted", rng)
        rows.append({"destination": site, "requesters": x.pid.nunique(), "accepted_of_displayed": pct(int(x.accepted.sum()), len(x)),
                     "cluster_95_interval": f"{100*l:.1f}-{100*h:.1f}%",
                     "accepted_of_explicit": pct(int(x[x.explicit].accepted.sum()), int(x.explicit.sum()))})
    piv = r.groupby(["pid", "site"]).accepted.mean().unstack()
    full = piv.dropna()
    fr = friedmanchisquare(full.social, full.chatbot, full.search)
    gee_site = smf.gee("acc ~ C(site, Treatment('social'))", "pid", r.assign(acc=r.accepted.astype(int)),
                       family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable()).fit()
    save(pd.DataFrame(rows), "rq2_by_destination", "RQ2: acceptance by destination",
         f"Within participants with suggestions on all three destinations (n = {len(full)}): mean acceptance social {full.social.mean():.2f}, "
         f"chatbot {full.chatbot.mean():.2f}, search {full.search.mean():.2f}; Friedman chi2 = {fr.statistic:.2f}, p = {fr.pvalue:.3f}. "
         f"GEE (logit, participant clusters), odds ratios versus social: chatbot {np.exp(gee_site.params.iloc[1]):.2f} "
         f"(p = {gee_site.pvalues.iloc[1]:.3f}), search {np.exp(gee_site.params.iloc[2]):.2f} (p = {gee_site.pvalues.iloc[2]:.3f}).")

    # Acceptance by destination, separately for requests in which the explanation panel (the only place the
    # risk score is shown) was opened. No resampling here, so the random stream of later sections is unchanged.
    opened_ids = set(a[a.explanation_open_count > 0].attempt_id)
    rp = r.assign(acc=r.accepted.astype(int), panel=r.attempt_id.isin(opened_ids))
    rows = []
    for lab, x in [("opened", rp[rp.panel]), ("not opened", rp[~rp.panel])]:
        g = smf.gee("acc ~ C(site, Treatment('social'))", "pid", x, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Exchangeable()).fit()
        ci = np.exp(g.conf_int())
        for i, site in enumerate(["social", "chatbot", "search"]):
            y = x[x.site == site]
            rows.append({"panel": lab, "destination": site, "requests": y.attempt_id.nunique(), "participants": y.pid.nunique(),
                         "accepted_of_displayed": pct(int(y.acc.sum()), len(y)),
                         "odds_ratio_vs_social": "" if i == 0 else round(float(np.exp(g.params.iloc[i])), 2),
                         "ci_low": "" if i == 0 else round(float(ci.iloc[i, 0]), 2),
                         "ci_high": "" if i == 0 else round(float(ci.iloc[i, 1]), 2)})
    g = smf.gee("acc ~ panel", "pid", rp.assign(panel=rp.panel.astype(int)), family=sm.families.Binomial(),
                cov_struct=sm.cov_struct.Exchangeable()).fit()
    ci = np.exp(g.conf_int().loc["panel"])
    nsites = a[a.attempt_id.isin(opened_ids)].groupby("pid").site.nunique().value_counts().sort_index()
    save(pd.DataFrame(rows), "rq2_by_destination_and_panel", "RQ2: acceptance by destination, by whether the explanation panel was opened",
         f"Panel opened in {len(opened_ids)} of {len(a)} requests. Participants by number of websites on which they opened it: "
         f"{', '.join(f'{k} website(s): {v}' for k, v in nsites.items())}. Acceptance with the panel opened "
         f"{pct(int(rp[rp.panel].acc.sum()), int(rp.panel.sum()))}, not opened {pct(int(rp[~rp.panel].acc.sum()), int((~rp.panel).sum()))}; "
         f"odds ratio {np.exp(g.params['panel']):.2f} ({ci.iloc[0]:.2f}-{ci.iloc[1]:.2f}). Website, task, score and anonymisation level "
         "vary together, so these figures do not isolate the risk score.")

    # Ways of exercising control other than Dismiss.
    flagged = w.groupby(["pid", "site"]).size().unstack(fill_value=0) > 0
    asked = a.groupby(["pid", "site"]).size().unstack(fill_value=0).reindex(index=flagged.index, columns=flagged.columns, fill_value=0) > 0
    skipped = (flagged & ~asked).any(axis=1) & asked.any(axis=1)
    und = r[~r.explicit]

    def und_row(label, x):
        return (label, f"{len(x)} suggestions, {x.attempt_id.nunique()} requests, {x.pid.nunique()} participants")

    oc_tab = pd.DataFrame([
        ("Never requested suggestions", pct(int((~D.requester).sum()), len(D))),
        ("Requesters who saw flagged text on at least one website without requesting there", pct(int(skipped.sum()), int(D.requester.sum()))),
        und_row("Suggestions left without a decision", und),
        und_row("... still open when the participant left the page (unresolved)", und[und.outcome == "unresolved"]),
        und_row("... invalidated because the participant edited the text", und[und.outcome == "invalidated"]),
        und_row("... no recorded end (pending)", und[und.outcome == "pending"]),
        ("Participants who dismissed at least one suggestion", pct(r[r.outcome == "dismissed"].pid.nunique(), int(D.requester.sum()))),
    ], columns=["measure", "value"])
    save(oc_tab, "rq2_other_control", "RQ2: ways of exercising control other than Dismiss")

    ids = sorted(la)
    ag = []
    for dim in ["privacy", "utility"]:
        xa, xb = [la[k][dim] for k in ids], [lb[k][dim] for k in ids]
        po, kp = kappa(xa, xb)
        ag.append({"dimension": dim, "rules": len(ids), "same_label": int(round(po * len(ids))), "cohen_kappa": round(kp, 2) if kp == kp else np.nan,
                   "labels_author": str({k: xa.count(k) for k in sorted(set(xa))}), "labels_non_author": str({k: xb.count(k) for k in sorted(set(xb))})})
    xa = ["P" if la[k]["utility"] == "P" else "not P" for k in ids]
    xb = ["P" if lb[k]["utility"] == "P" else "not P" for k in ids]
    po, kp = kappa(xa, xb)
    ag.append({"dimension": "utility, preserves against reduces or breaks", "rules": len(ids), "same_label": int(round(po * len(ids))),
               "cohen_kappa": round(kp, 2), "labels_author": str({k: xa.count(k) for k in sorted(set(xa))}),
               "labels_non_author": str({k: xb.count(k) for k in sorted(set(xb))})})
    save(pd.DataFrame(ag), "rq2_annotation_agreement", "RQ2: agreement between the two annotators on the 21 replacement rules")

    first = {"/".join(v): v[0] for v in RULES.values()}
    rr = r.groupby("rule").agg(displayed=("accepted", "size"), accepted=("accepted", "sum"),
                               dismissed=("outcome", lambda x: (x == "dismissed").sum()),
                               utility_author=("utility_a", "first"), utility_non_author=("utility_b", "first")).reset_index()
    rr.insert(1, "task", rr.rule.map(lambda k: la[first[k]]["task"]))
    rr.insert(2, "information", rr.rule.map(lambda k: "; ".join(la[i]["information"] for i in k.split("/"))))
    rr.insert(3, "replacement", rr.rule.map(lambda k: "; ".join(la[i]["replacement"] for i in k.split("/"))))
    rr["privacy_author"] = rr.rule.map(lambda k: one_label(la, k.split("/"), "privacy"))
    rr["privacy_non_author"] = rr.rule.map(lambda k: one_label(lb, k.split("/"), "privacy"))
    rr["accept_pct"] = (100 * rr.accepted / rr.displayed).round(1)
    save(rr, "rq2_replacement_rules", "RQ2: replacement rules with the annotators' labels and the outcomes of their suggestions",
         f"Total displayed {int(rr.displayed.sum())}, accepted {int(rr.accepted.sum())}. Utility: P preserves, R reduces, B breaks.")

    def split(x, disputed=None, extra=()):
        u = x.utility.replace("disputed", disputed) if disputed else x.utility
        x = x.assign(u=u)[lambda d: d.u != "disputed"]
        return x.assign(notp=((x.u != "P") | x.rule.isin(extra)).astype(int), acc=x.accepted.astype(int))

    bulk = set(r[r.action_source == "apply_all"].attempt_id)       # requests in which Apply All was used
    bulk_pids = set(r[r.action_source == "apply_all"].pid)        # participants who ever used Apply All
    nobulk = r[~r.attempt_id.isin(bulk)]
    rows = []
    for label, x in [("agreed labels", split(r)), ("disputed rule counted as preserving", split(r, "P")),
                     ("disputed rule counted as not preserving", split(r, "R")),
                     ("names in the caption request counted as not preserving", split(r, extra=("R07",))),
                     ("explicit decisions only", split(r[r.explicit])), ("chatbot only", split(r[r.site == "chatbot"])),
                     ("requests without Apply All", split(nobulk)),
                     ("requests without Apply All, names in the caption request counted as not preserving", split(nobulk, extra=("R07",))),
                     ("participants who never used Apply All", split(r[~r.pid.isin(bulk_pids)]))]:
        no, pr = x[x.notp == 1], x[x.notp == 0]
        pp = x.groupby(["pid", "notp"]).acc.mean().unstack().dropna()
        g = smf.gee("acc ~ notp", "pid", x, family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable()).fit()
        ci = np.exp(g.conf_int().loc["notp"])
        rows.append({"scope": label, "not_preserved_accepted": pct(int(no.acc.sum()), len(no)), "preserved_accepted": pct(int(pr.acc.sum()), len(pr)),
                     "gee_odds_ratio_not_preserved": round(float(np.exp(g.params["notp"])), 2), "gee_95_ci": f"{ci.iloc[0]:.2f}-{ci.iloc[1]:.2f}",
                     "gee_p": round(float(g.pvalues["notp"]), 3), "participants_with_both": len(pp),
                     "not_preserved_higher/equal/lower": f"{int((pp[1] > pp[0]).sum())}/{int((pp[1] == pp[0]).sum())}/{int((pp[1] < pp[0]).sum())}"})
    lv = r.groupby("utility").agg(n=("accepted", "size"), acc=("accepted", "sum"))
    rq = r.groupby("attempt_id").agg(n=("accepted", "size"), acc=("accepted", "sum"))
    rq = rq[rq.n >= 2]
    save(pd.DataFrame(rows), "rq2_acceptance_by_utility", "RQ2: acceptance by the utility label of the replacement",
         "An odds ratio below 1 means replacements that reduce or break utility were accepted less often than those that preserve it. "
         + "By label: " + "; ".join(f"{k} {pct(int(v.acc), int(v.n))}" for k, v in lv.iterrows()) + ". "
         + f"Requests showing two or more suggestions: {len(rq)}; all accepted {int((rq.acc == rq.n).sum())}, none accepted {int((rq.acc == 0).sum())}, "
         f"some accepted {int(((rq.acc > 0) & (rq.acc < rq.n)).sum())}.")

    # Outcome of displayed suggestions by utility label, with accepted suggestions split by how they were accepted.
    so = split(r)
    so["kind"] = np.where(so.notp == 1, "Reduces or breaks utility", "Preserves utility")
    so["result"] = np.select([so.outcome.eq("accepted") & so.action_source.eq("individual"),
                              so.outcome.eq("accepted"), so.outcome.eq("dismissed")],
                             ["accepted_individually", "accepted_in_bulk", "dismissed"], "left_undecided")
    ou = pd.crosstab(so.kind, so.result).reindex(columns=["accepted_individually", "accepted_in_bulk", "dismissed", "left_undecided"],
                                                 fill_value=0)
    ou.insert(0, "displayed", ou.sum(axis=1))
    for c in ["accepted_individually", "accepted_in_bulk", "dismissed", "left_undecided"]:
        ou[c + "_pct"] = (100 * ou[c] / ou.displayed).round(1)
    save(ou.reset_index().rename(columns={"kind": "replacement"}), "rq2_outcomes_by_utility",
         "RQ2: outcome of displayed suggestions by utility label",
         "Labels the two annotators agree on; the disputed rule is excluded. Left undecided: unresolved, invalidated or pending.")

    # Request and participant levels, for all requests and without the requests in which Apply All was used.
    def by_request(x):
        g = x.groupby("attempt_id").agg(pid=("pid", "first"), n=("accepted", "size"), acc=("accepted", "sum"))
        for k, sel in [("p", x.utility == "P"), ("n", x.utility.isin(["R", "B"]))]:
            c = x[sel].groupby("attempt_id").accepted.agg(["size", "sum"])
            g["n_" + k], g["a_" + k] = c["size"], c["sum"]
        return g.fillna(0)

    def levels(x):
        g = by_request(x)
        both = g[(g.n_p > 0) & (g.n_n > 0)]
        rp, rn = both.a_p / both.n_p, both.a_n / both.n_n
        pp = split(x).groupby(["pid", "notp"]).acc.mean().unstack().dropna()
        return [("Requests", len(g)), ("Requests: participants", g.pid.nunique()),
                ("Requests: every suggestion accepted", int((g.acc == g.n).sum())),
                ("Requests: no suggestion accepted", int((g.acc == 0).sum())),
                ("Requests: some accepted", int(((g.acc > 0) & (g.acc < g.n)).sum())),
                ("Requests: some accepted, participants", g[(g.acc > 0) & (g.acc < g.n)].pid.nunique()),
                ("Requests displaying both kinds", len(both)), ("Requests displaying both kinds: participants", both.pid.nunique()),
                ("Both kinds: accepted at the same rate", int((rp == rn).sum())),
                ("Both kinds: same rate, every suggestion accepted", int((both.acc == both.n).sum())),
                ("Both kinds: same rate, no suggestion accepted", int((both.acc == 0).sum())),
                ("Both kinds: preserving kind accepted at a higher rate", int((rp > rn).sum())),
                ("Both kinds: other kind accepted at a higher rate", int((rp < rn).sum())),
                ("Participants shown both kinds", len(pp)),
                ("Participants: preserving kind accepted at a higher rate", int((pp[0] > pp[1]).sum())),
                ("Participants: both kinds accepted at the same rate", int((pp[0] == pp[1]).sum())),
                ("Participants: other kind accepted at a higher rate", int((pp[0] < pp[1]).sum()))]

    la_, lb_ = levels(r), levels(nobulk)
    sel = pd.DataFrame({"measure": [k for k, _ in la_], "all_requests": [v for _, v in la_], "without_apply_all": [v for _, v in lb_]})
    save(sel, "rq2_selectivity", "RQ2: acceptance at the request and participant levels, with and without bulk acceptance",
         "Without Apply All: the requests in which Apply All was used are removed. Both kinds: replacements labelled as preserving utility "
         "and replacements labelled as reducing or breaking it, on the labels the annotators agree on. Rates are compared within a request "
         "(requests displaying both kinds) or within a participant (participants shown both kinds).")

    # How the requests that displayed both kinds ended, for all of them and for the health query alone.
    def both_kinds(x, scope):
        g = by_request(x)
        g["bulk"] = x.groupby("attempt_id").action_source.apply(lambda s_: (s_ == "apply_all").any())
        b = g[(g.n_p > 0) & (g.n_n > 0)]
        rp, rn = b.a_p / b.n_p, b.a_n / b.n_n
        full, some = b.acc == b.n, (b.acc > 0) & (b.acc < b.n)
        return {"scope": scope, "requests": len(b), "participants": b.pid.nunique(),
                "all_accepted_with_apply_all": int((full & b.bulk).sum()), "all_accepted_individually": int((full & ~b.bulk).sum()),
                "none_accepted": int((b.acc == 0).sum()), "some_accepted": int(some.sum()),
                "some_preserving_kind_higher": int((some & (rp > rn)).sum()), "some_other_kind_higher": int((some & (rp < rn)).sum()),
                "participants_with_some_accepted": b[some].pid.nunique()}

    save(pd.DataFrame([both_kinds(r, "All requests displaying both kinds"), both_kinds(r[r.task == "chat_health"], "Health query only")]),
         "rq2_both_kinds_requests", "RQ2: how the requests that displayed both kinds of replacement ended",
         "Both kinds: replacements labelled as preserving utility and replacements labelled as reducing or breaking it, on the labels "
         "the annotators agree on. All such requests were on the chatbot (health query or caption request). Some accepted: some but "
         "not all suggestions; participants_with_some_accepted counts participants with at least one such request in the scope.")

    brk = r[r.utility == "B"]
    bp = brk.groupby("pid").accepted.agg(["size", "sum"])
    ab = split(r).groupby(["pid", "notp"]).acc.agg(["size", "sum"]).unstack(fill_value=0)
    ab = ab[(ab["size"][0] > 0) & (ab["size"][1] > 0)]
    never = r[~r.pid.isin(bulk_pids)]
    bb = pd.DataFrame([
        ("Requests in which Apply All was used", pct(len(bulk), r.attempt_id.nunique())),
        ("Participants who ever used Apply All", pct(len(bulk_pids), r.pid.nunique())),
        ("Breaking replacements accepted", pct(int(brk.accepted.sum()), len(brk))),
        ("... of the accepted, made with Apply All", pct(int((brk.accepted & (brk.action_source == "apply_all")).sum()), int(brk.accepted.sum()))),
        ("... accepted in requests without Apply All", pct(int(brk[~brk.attempt_id.isin(bulk)].accepted.sum()), int((~brk.attempt_id.isin(bulk)).sum()))),
        ("Participants shown a breaking replacement", len(bp)),
        ("... accepted at least one", pct(int((bp["sum"] > 0).sum()), len(bp))),
        ("... accepted every one shown", pct(int((bp["sum"] == bp["size"]).sum()), len(bp))),
        ("... accepted none", pct(int((bp["sum"] == 0).sum()), len(bp))),
        ("Participants shown both kinds who accepted every preserving replacement and no other",
         pct(int(((ab["sum"][0] == ab["size"][0]) & (ab["sum"][1] == 0)).sum()), len(ab))),
        ("Requests without Apply All: suggestions accepted", pct(int(nobulk.accepted.sum()), len(nobulk))),
        ("Requests without Apply All: participants who accepted anything", pct(nobulk[nobulk.accepted].pid.nunique(), nobulk.pid.nunique())),
        ("Participants who never used Apply All: suggestions accepted", pct(int(never.accepted.sum()), len(never))),
        ("Participants who never used Apply All: accepted anything", pct(never[never.accepted].pid.nunique(), never.pid.nunique())),
    ], columns=["measure", "value"])
    save(bb, "rq2_bulk_and_breaking", "RQ2: bulk acceptance and replacements labelled as breaking utility",
         "Breaking: the two rules both annotators labelled B (destination in the social post, health condition in the health query).")

    sel = D.QID75.map(lambda v: [str(x) for x in v] if isinstance(v, list) else ([] if v is None or (isinstance(v, float) and np.isnan(v)) else [str(v)]))
    rs = pd.DataFrame([{"choice_code": k, "participants": int(sel.map(lambda v: k in v).sum())} for k in sorted({c for v in sel for c in v})])
    save(rs, "rq2_override_reasons", "RQ2: reasons selected for dismissing or overriding (multiple response)",
         f"{int((sel.map(len) > 0).sum())} participants selected at least one reason. Choice codes follow the survey export; "
         "see materials/survey_instrument.md for the wording.")

    # ---- RQ3 ---------------------------------------------------------------
    pairs = [("cf_read", "cf_backend", "Reading text vs text sent to backend"),
             ("cf_read", "cf_meta", "Reading text vs website details sent"),
             ("cf_backend", "cf_meta", "Text sent vs website details sent")]
    rows, ps = [], []
    for x, y, lab in pairs:
        d = D[[x, y]].dropna()
        wl = wilcoxon(d[x], d[y])
        ps.append(wl.pvalue)
        rows.append({"comparison": lab, "pairs": len(d), "first_higher": int((d[x] > d[y]).sum()),
                     "equal": int((d[x] == d[y]).sum()), "first_lower": int((d[x] < d[y]).sum()), "wilcoxon_p": wl.pvalue})
    cp = pd.DataFrame(rows)
    cp["holm_p"] = holm(ps)
    save(cp, "rq3_comfort_paired", "RQ3: paired comfort comparisons")

    nec = D[D.a_necessary >= 4]
    rq = D[D.requester]
    acc_p = D[D.accepted > 0]
    rq3 = pd.DataFrame([
        ("Agree access is necessary", pct(len(nec), len(D))),
        ("... of whom uncomfortable with text sent to backend", pct(int((nec.cf_backend <= 2).sum()), len(nec))),
        ("... of whom not comfortable (uncomfortable or neutral)", pct(int((nec.cf_backend <= 3).sum()), len(nec))),
        ("... of whom would take fewer features for less access", pct(int((nec.a_fewer >= 4).sum()), int(nec.a_fewer.notna().sum()))),
        ("Expected mostly local processing", pct(int((D.e_local >= 4).sum()), len(D))),
        ("Expected local and did not expect external processing", pct(int(((D.e_local >= 4) & (D.e_ext <= 3)).sum()), len(D))),
        ("Requesters (sent text to backend before the disclosure)", str(len(rq))),
        ("... later uncomfortable with text sent to backend", pct(int((rq.cf_backend <= 2).sum()), len(rq))),
        ("... later neutral", pct(int((rq.cf_backend == 3).sum()), len(rq))),
        ("... later comfortable", pct(int((rq.cf_backend >= 4).sum()), len(rq))),
        ("... had expected mostly local processing", pct(int((rq.e_local >= 4).sum()), len(rq))),
        ("Accepted at least one suggestion, later uncomfortable with backend", pct(int((acc_p.cf_backend <= 2).sum()), len(acc_p))),
    ], columns=["measure", "value"])
    save(rq3, "rq3_necessity_and_prior_transmission", "RQ3: necessity, expectations and transmission before disclosure")

    # Expectation (before the disclosure) against comfort with text being sent (after it).
    def expect_rows(x, scope):
        loc = x.e_local >= 4
        groups = [("Local expected; external uncertain or unexpected", loc & (x.e_ext <= 3)),
                  ("... of whom external unexpected (answered probably or definitely not)", loc & (x.e_ext <= 2)),
                  ("... of whom external uncertain (answered not sure)", loc & (x.e_ext == 3)),
                  ("Any other answer", ~(loc & (x.e_ext <= 3))),
                  ("... of whom expected some information to be sent externally", x.e_ext >= 4),
                  ("All", pd.Series(True, index=x.index))]
        return [{"scope": scope, "expectation": lab, "uncomfortable": int((x[m].cf_backend <= 2).sum()),
                 "neutral": int((x[m].cf_backend == 3).sum()), "comfortable": int((x[m].cf_backend >= 4).sum()), "n": int(m.sum())}
                for lab, m in groups]

    save(pd.DataFrame(expect_rows(rq, "Requesters (sent text)") + expect_rows(D[~D.requester], "Non-requesters")
                      + expect_rows(D, "All participants")), "rq3_expectation_by_comfort",
         "RQ3: expectation about processing by comfort with text being sent to the backend",
         "Expectation items: 4-5 = probably or definitely yes, 3 = not sure, 1-2 = probably or definitely not. Comfort: 1-2 uncomfortable, "
         "3 neutral, 4-5 comfortable.")

    # What reached the assistant. Every request sends the text of the field. A first transmission is a participant's first
    # request for one of the three persona content items; a repeated transmission is a later request for an item already sent.
    # A repeated transmission may also contain new information. Manual edits are those recorded while suggestions were open;
    # the final text was not captured.
    content = {"social_post": "trip post", "chat_caption": "trip post", "chat_health": "health query",
               "search_bank": "bank notification", "chat_other": "bank notification"}
    per = r.groupby("attempt_id").agg(shown=("accepted", "size"), acc=("accepted", "sum"),
                                      inval=("outcome", lambda s: int((s == "invalidated").sum())))
    e = a.merge(per, left_on="attempt_id", right_index=True, how="left").fillna({"shown": 0, "acc": 0, "inval": 0})
    e["content"] = e.task.map(content).fillna("unknown")
    e = e.sort_values(["pid", "requested_at"])
    e["new"] = e.groupby(["pid", "content"]).cumcount() == 0
    e["edit"] = (e.inval > 0) | (e.end_reason == "edited")

    def transmission_row(label, m):
        return {"requests": label, "all": int(m.sum()), "first_transmissions": int((m & e.new).sum()), "repeated_transmissions": int((m & ~e.new).sum())}

    save(pd.DataFrame([transmission_row("All requests", pd.Series(True, index=e.index)),
                       transmission_row("At least one suggestion accepted", e.acc > 0),
                       transmission_row("No suggestion accepted", e.acc == 0),
                       transmission_row("... manual edit recorded", (e.acc == 0) & e.edit),
                       transmission_row("... no manual edit recorded", (e.acc == 0) & ~e.edit)]),
         "rq3_transmission_requests", "RQ3: what followed each transfer of text to the assistant",
         "First transmission: a participant's first request for a content item; repeated transmission: a later request for an item already "
         "sent. Manual edits are those recorded while the suggestions were open. The text of a field is recorded only when suggestions "
         "are requested, so the final text was not captured and these figures do not measure what a destination website would have received.")

    unit = e.groupby(["pid", "content"]).agg(acc=("acc", "sum"), edit=("edit", "any")).reset_index()
    never = e.groupby("pid").acc.sum()
    nev = e[e.pid.isin(never[never == 0].index)]
    rep = e[~e.new]
    no_acc = e[e.acc == 0]
    ex_tab = pd.DataFrame([
        ("Requests that ended without an accepted suggestion", pct(len(no_acc), len(e)), f"{no_acc.pid.nunique()} participants"),
        ("... with neither an acceptance nor a manual edit", pct(int((~no_acc.edit).sum()), len(e)), f"{no_acc[~no_acc.edit].pid.nunique()} participants"),
        ("Participants who sent text and never accepted a suggestion", pct(int((never == 0).sum()), len(never)),
         f"{len(nev)} requests, {int(nev.shown.sum())} suggestions shown, {nev[nev.edit].pid.nunique()} edited by hand, "
         f"{int((r[r.pid.isin(nev.pid)].outcome == 'dismissed').sum())} dismissals"),
        ("Displayed suggestions applied", pct(int(r.accepted.sum()), len(r)), ""),
        ("First transmissions of each content item", str(int(e.new.sum())),
         "; ".join(f"{k}: {v}" for k, v in e[e.new].content.value_counts().items())),
        ("Repeated transmissions of a content item already sent", str(len(rep)),
         f"{rep.pid.nunique()} participants; {int((rep.content == 'trip post').sum())} concern the trip post, "
         f"{int((rep.task == 'chat_caption').sum())} of them in the caption request"),
        ("Content items sent with no suggestion accepted in any request for that item", pct(int((unit.acc == 0).sum()), len(unit)),
         f"{unit[unit.acc == 0].pid.nunique()} participants"),
        ("... and no manual edit recorded either", pct(int(((unit.acc == 0) & ~unit.edit).sum()), len(unit)),
         f"{unit[(unit.acc == 0) & ~unit.edit].pid.nunique()} participants"),
    ], columns=["measure", "value", "note"])
    save(ex_tab, "rq3_transmission_summary", "RQ3: text sent to the assistant without an accepted suggestion")

    # ---- RQ4 ---------------------------------------------------------------
    rel = pd.DataFrame([{"scale": COMPOSITE_LABELS[k], "items": len(v), "cronbach_alpha": cronbach(D[v]),
                         "mean": D[k].mean(), "sd": D[k].std(ddof=1)} for k, v in COMPOSITES.items()])
    six_scale = D[DATA_SIX_ITEMS].mean(axis=1)
    rel = pd.concat([rel, pd.DataFrame([{"scale": "Data-practice comfort, six-item scale (sensitivity analysis)", "items": len(DATA_SIX_ITEMS),
                                         "cronbach_alpha": cronbach(D[DATA_SIX_ITEMS]), "mean": six_scale.mean(),
                                         "sd": six_scale.std(ddof=1)}])], ignore_index=True)
    save(rel, "rq4_scale_reliability", "RQ4: scale reliability")

    # The comfort scale is the mean of the four comfort ratings. A six-item scale that adds two judgements of the
    # access (necessary, reasonable) is a sensitivity analysis. Two random generators are used:
    # the six-item scale and the other four scales use `rng`; the four-item scale and the two further compositions use `rng_s`.
    rng_s = np.random.default_rng(SEED + 1)
    req = D.requester
    others = ["UNDER", "BURDEN", "CONTROL", "CONCERN"]
    xs = ["DATA"] + others
    six = D[DATA_SIX_ITEMS].mean(axis=1)

    def corr_row(label, x, g):
        rho, lo, hi, nn = boot_spearman(x, D.ADOPT, g)
        rho2, lo2, hi2, n2 = boot_spearman(x, D.w_use, g)
        return {"construct": label, "n": nn, "rho_with_adoption_scale": rho, "ci_low": lo, "ci_high": hi,
                "rho_with_willingness_item": rho2, "item_ci_low": lo2, "item_ci_high": hi2, "item_n": n2}

    def regression(comfort, g):
        d = D[["ADOPT"] + others].assign(DATA=comfort)[["ADOPT"] + xs].dropna().reset_index(drop=True)
        b, r2 = std_betas(d, "ADOPT", xs)
        boots = np.array([std_betas(d.iloc[g.integers(0, len(d), len(d))], "ADOPT", xs)[0] for _ in range(N_BOOT)])
        loo = np.array([std_betas(d.drop(i), "ADOPT", xs)[0] for i in range(len(d))])
        tab = pd.DataFrame({"predictor": [COMPOSITE_LABELS[x] for x in xs], "std_beta": b,
                            "ci_low": np.percentile(boots, 2.5, axis=0), "ci_high": np.percentile(boots, 97.5, axis=0),
                            "leave_one_out_min": loo.min(axis=0), "leave_one_out_max": loo.max(axis=0)})
        return tab, r2, len(d)

    def sens_row(label, items, c, tab, r2):
        sc = D[items].mean(axis=1)
        return {"comfort_scale": label, "items": len(items), "cronbach_alpha": cronbach(D[items]), "n": c["n"],
                "rho_with_adoption_scale": c["rho_with_adoption_scale"], "ci_low": c["ci_low"], "ci_high": c["ci_high"],
                "rho_with_willingness_item": c["rho_with_willingness_item"], "item_ci_low": c["item_ci_low"],
                "item_ci_high": c["item_ci_high"], "rho_requesters_only": spearmanr(sc[req], D.ADOPT[req]).statistic,
                "std_beta_in_regression": tab.std_beta[0], "beta_ci_low": tab.ci_low[0], "beta_ci_high": tab.ci_high[0],
                "regression_r2": r2}

    c6 = corr_row("Data-practice comfort, six-item scale", six, rng)
    rest = [corr_row(COMPOSITE_LABELS[k], D[k], rng) for k in others]
    for item, lab in [("cf_backend", "Item: comfort, text sent to backend"), ("cf_read", "Item: comfort, tool reads text"),
                      ("b_interrupt", "Item: interrupted more than liked"), ("b_effort", "Item: too much effort"),
                      ("u_score", "Item: understood the risk score")]:
        rest.append(corr_row(lab, D[item], rng))
    reg6, r2_6, n6 = regression(six, rng)

    c4 = corr_row(COMPOSITE_LABELS["DATA"], D.DATA, rng_s)
    reg4, r2_4, n4 = regression(D.DATA, rng_s)

    save(pd.DataFrame([c4] + rest), "rq4_adoption_correlates", "RQ4: what goes with adoption intent (Spearman, bootstrap 95% intervals)",
         "Data-practice comfort is the mean of the four comfort ratings. The correlations were not tested against one another.")
    save(reg4, "rq4_adoption_regression", "RQ4: adoption intent regressed on all five constructs",
         f"Ordinary least squares on standardised scale scores, n = {n4}, R2 = {r2_4:.2f}. Data-practice comfort is the mean of the "
         "four comfort ratings. Intervals are bootstrap percentile intervals.")
    save(reg6, "rq4_adoption_regression_six_item", "RQ4: the same regression with the six-item comfort scale",
         f"n = {n6}, R2 = {r2_6:.2f}. The six-item scale adds two judgements of the access (necessary, reasonable) to the four comfort ratings.")

    # Sensitivity of the comfort-adoption association to how the comfort scale is composed.
    sens = [sens_row("Four comfort ratings: three specific items and overall comfort (main analysis)", COMPOSITES["DATA"], c4, reg4, r2_4),
            sens_row("Six items: the four comfort ratings, access necessary, access reasonable", DATA_SIX_ITEMS, c6, reg6, r2_6)]
    for lab, items in [("Three specific comfort ratings, without overall comfort", ["cf_read", "cf_backend", "cf_meta"]),
                       ("Access judged necessary and reasonable (the two items outside the comfort scale)", ["a_necessary", "a_reasonable"])]:
        sc = D[items].mean(axis=1)
        c = corr_row(lab, sc, rng_s)
        tab, r2s, _ = regression(sc, rng_s)
        sens.append(sens_row(lab, items, c, tab, r2s))
    save(pd.DataFrame(sens), "rq4_comfort_scale_sensitivity",
         "RQ4: comfort-adoption association under different compositions of the comfort scale",
         "Spearman correlations with bootstrap 95% intervals. The regression uses the scale in each row as the comfort predictor and "
         "keeps the other four predictors. The four-item scale holds only comfort ratings and is the main result; the six-item scale "
         "adds two judgements of the access. All ratings come from the same post-use questionnaire, after the disclosure, so the "
         "association may partly reflect a general attitude towards the assistant; it is not evidence that comfort causes adoption.")

    bk = pd.cut(D.cf_backend, [0, 2, 3, 5], labels=["Uncomfortable", "Neutral", "Comfortable"])
    wk = pd.cut(D.w_use, [0, 2, 3, 5], labels=["Unwilling", "Neutral", "Willing"])
    save(pd.crosstab(bk, wk).reset_index().rename(columns={"cf_backend": "comfort_text_sent_to_backend"}),
         "rq4_willing_by_backend_comfort", "RQ4: willingness by comfort with text sent to the backend")

    # ---- Appendix checks ---------------------------------------------------
    def survey_summary(x):
        rho = spearmanr(x.DATA, x.ADOPT).statistic if len(x) > 3 else np.nan
        return {"n": len(x), "score_item_correct": pct(int(x.k_score_ok.sum()), len(x)),
                "comfortable_reading": pct(int((x.cf_read >= 4).sum()), len(x)),
                "comfortable_backend": pct(int((x.cf_backend >= 4).sum()), len(x)),
                "expected_local": pct(int((x.e_local >= 4).sum()), len(x)),
                "willing": pct(int((x.w_use >= 4).sum()), int(x.w_use.notna().sum())),
                "want_recommend_i_decide": pct(int((x.p_control == 5).sum()), len(x)),
                "rho_data_comfort_adoption": round(rho, 3)}
    grp = {"All participants": D, "Requesters only": D[D.requester], "Never requested": D[~D.requester]}
    save(pd.DataFrame({k: survey_summary(v) for k, v in grp.items()}).T.reset_index().rename(columns={"index": "group"}),
         "appendix_survey_by_group", "Appendix: survey results by requester status")

    # ---- Planned tests ------------------------------------------------------
    rows, ps = [], []
    for lab, x, y in [("Context item correct with self-rated understanding of context dependence", D.k_ctx_ok.astype(float), D.u_ctx),
                      ("Overall comfort with data practices with willingness to use", D.cf_overall, D.w_use),
                      ("Perceived effort with willingness to use", D.b_effort, D.w_use)]:
        rho, lo, hi, nn = boot_spearman(x, y, rng)
        _, pv = perm_spearman(x, y, rng)
        ps.append(pv)
        rows.append({"planned_association": lab, "n": nn, "spearman_rho": rho, "ci_low": lo, "ci_high": hi, "permutation_p": pv})
    pl = pd.DataFrame(rows)
    pl["holm_p"] = holm(ps)
    save(pl, "planned_tests", "Planned tests (Spearman, bootstrap 95% interval, permutation p, Holm-adjusted)")

    # ---- Survey items and sample -------------------------------------------
    labels = {"c_bother": "Bothered when websites ask for personal information", "c_twice": "Thinks twice before sharing",
              "c_collect": "Websites collect too much",
              "u_flag": "Understood why information was flagged", "u_ctx": "Understood why advice differs across websites",
              "u_score": "Understood the risk score", "u_easy": "Advice easy to understand", "u_expl": "Explanations helped",
              "e_read": "Expected: reads typed text", "e_local": "Expected: mostly local processing",
              "e_ext": "Expected: sends information to external servers",
              "cf_read": "Comfortable: reading text", "cf_backend": "Comfortable: text sent to backend",
              "cf_meta": "Comfortable: website details and categories sent", "cf_overall": "Comfortable overall with data practices",
              "a_necessary": "Access is necessary", "a_reasonable": "Access is reasonable", "a_more": "Accesses more than expected",
              "a_fewer": "Prefer fewer features for less access",
              "b_interrupt": "Interrupted more than liked", "b_effort": "Too much effort", "b_manage": "Number of warnings manageable",
              "b_compat": "Protects privacy without preventing tasks", "b_riskinfl": "Risk level influenced following advice",
              "w_use": "Willing to use", "w_benefit": "Benefit justifies use", "w_fit": "Fits how I browse",
              "ct_override": "Could easily override", "ct_choice": "Enough control over suggestions"}
    it = pd.DataFrame([{"item": lab, "variable": v, "n": int(D[v].notna().sum()), "top_two": int((D[v] >= 4).sum()),
                        "middle": int((D[v] == 3).sum()), "bottom_two": int((D[v] <= 2).sum()),
                        "top_two_pct": round(100 * (D[v] >= 4).sum() / D[v].notna().sum(), 1)} for v, lab in labels.items()])
    save(it, "survey_items", "Survey items: responses in the top two, middle and bottom two of five options",
         "Top two = agree / comfortable / expected.")
    dm = []
    for v in ["age", "gender", "edu", "exp", "prior_ext"]:
        for code, cnt in D[v].value_counts().sort_index().items():
            dm.append({"variable": v, "choice_code": int(code), "participants": int(cnt)})
    save(pd.DataFrame(dm), "sample", "Sample description (choice codes follow the survey export)",
         f"Median session length {D.duration_s.median()/60:.1f} minutes (interquartile range "
         f"{D.duration_s.quantile(.25)/60:.1f}-{D.duration_s.quantile(.75)/60:.1f}).")
    op, nop = D[D.expl_attempts > 0], D[D.expl_attempts == 0]
    md.append(f"Expected mostly local processing: {pct(int((op.e_local >= 4).sum()), len(op))} of participants who opened the "
              f"explanation panel, {pct(int((nop.e_local >= 4).sum()), len(nop))} of those who never opened it.\n")
    md.append(f"Requests by site: {a.site.value_counts().to_dict()}; median requests per requester "
              f"{D[D.requester].attempts.median():.0f}; median suggestions per request {r.groupby('attempt_id').size().median():.0f}.\n")

    with open(f"{out}/RESULTS.md", "w") as f:
        f.write("\n".join(md))
    # participant-level files for figures.py: never publish this folder
    os.makedirs(f"{out}/private", exist_ok=True)
    D.drop(columns=["QID75"]).to_csv(f"{out}/private/participant_level.csv", index=False)
    r.drop(columns=["category"]).to_csv(f"{out}/private/suggestion_level.csv", index=False)
    a.to_csv(f"{out}/private/request_level.csv", index=False)
    print("\n".join(md))


if __name__ == "__main__":
    root = sys.argv[1]
    main(root, sys.argv[2])
