"""Registry of published comparators and how each one is used (C1).

Classes (plan, Workstream C):
  native          the published algorithm itself runs on the task, author code reproduced where available
  adapted         a deployment/switching rule had to be attached or the budget cap enforced; the published
                  guarantee does not transfer; reported as "adapted, not native"
  component-only  the published object is an inference or acquisition component, not a switching policy
  inapplicable    the action space or cost model does not map to two frozen models with a label price

`suite_name` is the policy name the simulator reports (None when the method is not in the replay suite).
`primary_candidate` marks methods that may enter the pre-specified primary comparison (Section C6): only
methods that are deployable on a loss-only replay stream and have a defined switching action.
"""

from __future__ import annotations

from dataclasses import dataclass

CLASSES = ("native", "adapted", "component-only", "inapplicable")


@dataclass(frozen=True)
class Baseline:
    key: str
    citation: str
    cls: str
    suite_name: str | None
    primary_candidate: bool
    author_code: str  # "reproduced", "unverified", "none located", "n/a"
    caveat: str


REGISTRY: tuple[Baseline, ...] = (
    Baseline("gated_deployment", "Karampatziakis et al., ICML 2021 (gated deployment)", "adapted", "gated_deployment", True,
             "n/a", "Confidence-sequence promotion gate re-implemented for the paired-loss task; our label cap and acquisition pacing are added. Kept separate from the EconomicStop result."),
    Baseline("discern", "DISCERN, arXiv:2609.17560", "adapted", "discern_style", False,
             "none located", "Earlier reading with OUR paced acquisition (not the printed protocol). Kept as a diagnostic: it is a handicapped DISCERN and must not be cited as the DISCERN comparison."),
    Baseline("discern_literal", "DISCERN as printed, arXiv:2609.17560 v2, Algorithm 1 (label every disagreement)", "adapted", "discern_literal", True,
             "none located", "Strongest reading: pi = 1 on disagreements, unit weights, CS on increments in [-1,1]. Only the hard budget cap is ours. Supersedes discern_style (paced acquisition) as the DISCERN comparator."),
    Baseline("smcs", "Arnold et al., sequential model confidence sets, arXiv:2404.18678", "component-only", "SMCS+retain-incumbent", False,
             "none located", "A confidence set is not a switching policy; a deployment rule is attached in the replay, so the result is for the attached rule."),
    Baseline("model_picker", "Karimi et al., AISTATS 2021", "adapted", "model_picker_adapter", False,
             "reproduced", "Query rule is disagreement-gated and instance-blind in the binary two-model task; the hard budget cap is an adapter decision."),
    Baseline("model_selector", "Okanovic et al., AISTATS 2025", "adapted", "model_selector_adapter", False,
             "none located", "Published method is pool-based with retrospective labelling; streaming use is a causal adaptation."),
    Baseline("online_llm_picker", "Turrin et al., arXiv:2610.01592", "adapted", "online_llm_picker", False,
             "none located", "Applicability to classification streams established from the paper; numerically unverified."),
    Baseline("xu_acquisition", "Xu, Karampatziakis, Mineiro, NeurIPS 2024 (active anytime-valid RCPS)", "component-only", "xu_acquisition_only", False,
             "unverified", "Author code does not run as shipped; acquisition component only, inside our certification; its label constraint is not our hard cap. U2 applies."),
    Baseline("cams", "Liu et al., CAMS, NeurIPS 2024", "adapted", None, False,
             "reproduced", "Needs an advice function fit on development features; our policy set is used, not the author's, so it is not reproducible as published. Not in the loss-only replay."),
    Baseline("variance_min", "Hara et al., Mach. Learn. 2024", "adapted", None, False,
             "reproduced", "Needs a development surrogate; a streaming IPW variant is a different estimator. Not in the loss-only replay."),
    Baseline("sawade", "Sawade et al., 2012 (calibrated active risk estimation)", "component-only", None, False,
             "none located", "Needs a calibrated posterior over features; estimator for risk, not a switching policy."),
    Baseline("drift2act", "Lamaakal et al., arXiv:2603.08578", "inapplicable", None, False,
             "none located", "Action space is recalibrate/TTA/rollback/retrain; two frozen models support only a restriction of it."),
    Baseline("expert_advice_costly_obs", "Reyzin, Saha, Wu, UAI 2026", "inapplicable", None, False,
             "n/a", "Charges per expert observed; one label here reveals both frozen models' losses, so the cost model does not map."),
    Baseline("p7s", "this work (settled-decision P7s on certified switching)", "native", "P7s_settled", False,
             "n/a", "The method under test; never counted as a comparator."),
)

BY_KEY = {b.key: b for b in REGISTRY}
BY_SUITE_NAME = {b.suite_name: b for b in REGISTRY if b.suite_name}


def validate() -> list[str]:
    """Structural checks: unique keys, known classes, primary candidates are in the replay suite."""
    problems = []
    if len(BY_KEY) != len(REGISTRY):
        problems.append("duplicate keys")
    for b in REGISTRY:
        if b.cls not in CLASSES:
            problems.append(f"{b.key}: unknown class {b.cls}")
        if b.primary_candidate and (b.suite_name is None or b.cls == "inapplicable"):
            problems.append(f"{b.key}: primary candidate must be a runnable, non-inapplicable policy")
    return problems


def primary_comparators() -> list[str]:
    return [b.suite_name for b in REGISTRY if b.primary_candidate]
