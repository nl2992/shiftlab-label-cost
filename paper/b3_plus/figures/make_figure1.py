"""Vector method figure from the measured spam replay; figures4papers styling."""
import json
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
from style import PALETTE as P, apply_style
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from b3_plus_experiments import episode_u
from b3_plus_policy import PlusParams, b1, run_plus_policies

def spam_run():
    """Labels per 100-event bin (mean over seeds) for P3b and P7s, and the mean promotion time."""
    z = np.load(ROOT / "docs/promising_directions/results/b3/losses/spam.npz")
    u = episode_u(0, 100, 2000)
    l0, l1 = (np.repeat(z[k][0].astype(np.int8)[:, None], 100, axis=1) for k in ("l0", "l1"))
    params = b1.Params(T=2000, delay=50, cq=0.05)
    ours = PlusParams(variant="P7s", acq_shape="settled")
    # multiplier 1 in every state is the incumbent pacer
    incumbent = PlusParams(
        variant="P7s", acq_shape="settled", settled_floor=1.0, use_hopeless=False
    )
    bins, promoted = [], None
    for plus in (incumbent, ours):
        out, objs = run_plus_policies(
            l0, l1, u, 200, 5.0, 0.05, params, [plus], trace=True, return_objs=True
        )
        bins.append(objs["P7s"].tr["ask"].mean(axis=1).reshape(20, 100).sum(axis=1))
        promoted = float(np.nanmean(out["P7s"]["t_prom"]))

    records = {}
    path = ROOT / "docs/promising_directions/results/b3_plus/spam__S0__h2000.jsonl"
    for line in path.read_text().splitlines():
        records.update(json.loads(line)["variants"])
    for b, name in zip(bins, ("P3b", "P7s")):
        assert abs(b.sum() - records[name]["mean_labels"]) < 0.05, (name, b.sum())
    return bins, promoted



def main():
    (incumbent, ours), promoted = spam_run()
    apply_style(9, axes_linewidth=1.2)
    fig = plt.figure(figsize=(6.5, 3.8))
    ax = fig.add_axes([.115,.52,.84,.37])
    events = np.arange(21)*100
    for values, label, color, marker, line in (
        (incumbent,"Ungated",P["red_strong"],"s","--"),
        (ours,"Settled-decision acquisition (ours)",P["blue_main"],"o","-"),
    ):
        cumulative = np.r_[0,np.cumsum(values)]
        ax.plot(events,cumulative,label=label,color=color,marker=marker,markevery=4,
                markersize=3.6,lw=1.8,ls=line)
        ax.text(2035,cumulative[-1],f"{cumulative[-1]:.0f}",va="center",fontsize=10,
                color=color,fontweight="bold")
    ax.axvline(promoted,color=P["dark"],lw=1.1,ls=":")
    ax.text(promoted+35,178,f"Promotion\nevent {promoted:.0f}",fontsize=8.5,va="top")
    ax.set_xlim(0,2200);ax.set_ylim(0,220)
    ax.set_xticks([0,500,1000,1500,2000]);ax.set_yticks([0,50,100,150,200])
    ax.set_xlabel("Event");ax.set_ylabel("Cumulative labels")
    ax.legend(loc="lower left",bbox_to_anchor=(0,1.01),ncol=2,fontsize=8.5,
              borderaxespad=0,handlelength=2.8,columnspacing=1.3)
    fig.text(.025,.96,"(a) Labels bought on spam",fontsize=10,fontweight="bold")

    loop = fig.add_axes([.02,.03,.53,.36]);loop.axis("off")
    loop.set_xlim(0,1);loop.set_ylim(0,1)
    loop.text(.01,.92,"(b) One event of the loop",fontsize=9,fontweight="bold")
    boxes = ((.02,"Issue","set $q_t$, freeze $\\lambda_t$"),
             (.36,"Release","label of event $t-d$"),
             (.70,"Decide","promote / roll back"))
    for x,head,body in boxes:
        loop.add_patch(FancyBboxPatch((x,.38),.28,.36,boxstyle="round,pad=0,rounding_size=.03",
                                     fc="white",ec=P["dark"],lw=1.0))
        loop.text(x+.14,.63,head,ha="center",va="center",fontsize=8.5,fontweight="bold")
        loop.text(x+.14,.48,body,ha="center",va="center",fontsize=7.5)
    arrow = dict(arrowstyle="-|>",lw=1.1,color=P["dark"],shrinkA=0,shrinkB=0,mutation_scale=9)
    for left in (.30,.64):
        loop.annotate("",xy=(left+.06,.56),xytext=(left,.56),arrowprops=arrow)
    # return path: Decide back to Issue
    loop.plot([.84,.84,.16],[.38,.19,.19],color=P["dark"],lw=1.1,solid_joinstyle="miter")
    loop.annotate("",xy=(.16,.38),xytext=(.16,.188),arrowprops=arrow)
    loop.text(.50,.14,"next event, $t+1$",ha="center",va="top",fontsize=8)

    states = fig.add_axes([.60,.03,.375,.36]);states.axis("off")
    states.set_xlim(0,1);states.set_ylim(0,1)
    states.text(0,.92,"(c) Acquisition multiplier $r_t$",fontsize=9,fontweight="bold")
    for y,state,detail,rate in (
        (.70,"SETTLED","challenger deployed and ahead","0"),
        (.47,"HOPELESS","promotion cannot repay $c_s$","0.25"),
        (.24,"Otherwise","paced rate","1"),
    ):
        states.text(0,y,state,fontsize=8.5,va="center")
        states.text(0,y-.095,detail,fontsize=7.5,va="center",color=P["grey"])
        states.text(1,y-.04,rate,fontsize=9.5,ha="right",va="center",fontweight="bold")
    states.text(0,.01,"Every state keeps $q_t \\geq p_{\\min}$",fontsize=8)
    fig.savefig(HERE / "fig1_method.pdf",facecolor="white",metadata={"CreationDate":None})
    fig.savefig(HERE / "fig1_method.png",dpi=300,facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
