#!/usr/bin/env python3
"""Reproduce figures from data/designs.csv. Requires pandas, numpy, matplotlib."""
from pathlib import Path
import pandas as pd, numpy as np, matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"figures"; OUT.mkdir(exist_ok=True)
df=pd.read_csv(ROOT/"data"/"designs.csv",dtype=str)
features=["quorum_sensing","hypoxia_sensing","glucose_sensing","external_inducer",
"lysis_release","secretion","surface_display","metabolic_rewiring",
"auxotrophy_or_toxin_antitoxin","genomic_integration"]
labels=["Quorum sensing","Hypoxia sensing","Glucose sensing","External inducer","Lysis release",
"Active secretion","Surface display","Metabolic rewiring","Containment","Genomic integration"]
m=df[features].replace("NR",np.nan).astype(float).to_numpy()
fig,ax=plt.subplots(figsize=(13,6)); cm=ListedColormap(["#eeeeee","#2a9d8f"]); cm.set_bad("#9b9b9b")
ax.imshow(np.ma.masked_invalid(m),aspect="auto",cmap=cm,vmin=0,vmax=1)
ax.set_xticks(range(len(features)),labels,rotation=35,ha="right")
ax.set_yticks(range(len(df)),df.design_id.str.replace("_"," "))
for i in range(m.shape[0]):
 for j in range(m.shape[1]): ax.text(j,i,"NR" if np.isnan(m[i,j]) else ("✓" if m[i,j] else "—"),ha="center",va="center",fontsize=8)
ax.set_title("Engineering features across eight E. coli therapeutic designs"); ax.set_xlabel("Feature"); ax.set_ylabel("Design")
fig.tight_layout(); fig.savefig(OUT/"figure1_engineering_heatmap.png",dpi=300,bbox_inches="tight"); plt.close(fig)
for col,fn,title in [("payload_class","figure2a_payload_frequency.png","Therapeutic payload classes"),("chassis_group","figure2b_chassis_frequency.png","Base chassis represented")]:
 c=df[col].value_counts(); fig,ax=plt.subplots(figsize=(9,5)); ax.barh(c.index[::-1],c.values[::-1]); ax.set_xlabel("Number of designs"); ax.set_title(title); fig.tight_layout(); fig.savefig(OUT/fn,dpi=300,bbox_inches="tight"); plt.close(fig)
# Similarity: calculate only over features known for both designs; NR is never treated as zero.
n=len(df); s=np.full((n,n),np.nan)
for i in range(n):
 for j in range(n):
  a=df.loc[i,features].replace("NR",np.nan); b=df.loc[j,features].replace("NR",np.nan)
  k=a.notna() & b.notna()
  av=a[k].astype(int).to_numpy()==1; bv=b[k].astype(int).to_numpy()==1
  u=np.logical_or(av,bv).sum(); inter=np.logical_and(av,bv).sum()
  s[i,j]=inter/u if u else (0.0 if k.any() else np.nan)
fig,ax=plt.subplots(figsize=(9,8)); im=ax.imshow(np.ma.masked_invalid(s),vmin=0,vmax=1,cmap="viridis")
lab=df.design_id.str.replace("_","\n").tolist(); ax.set_xticks(range(n),lab,rotation=55,ha="right",fontsize=7); ax.set_yticks(range(n),lab,fontsize=7)
for i in range(n):
 for j in range(n):
  if np.isfinite(s[i,j]): ax.text(j,i,f"{s[i,j]:.2f}",ha="center",va="center",fontsize=7)
fig.colorbar(im,ax=ax,label="Jaccard similarity"); ax.set_title("Pairwise similarity across known engineering features"); fig.tight_layout(); fig.savefig(OUT/"figure4_design_similarity.png",dpi=300,bbox_inches="tight"); plt.close(fig)
print("Figures regenerated in",OUT)


# Figure 3: categorical chassis -> strategy -> payload network.
# This is a descriptive map; edge weights are counts of designs.
from matplotlib.patches import FancyBboxPatch
edges=[
("EcN","Payload delivery",2),("EcN","Immune activation",2),
("EcN","Tumor metabolic remodeling",1),("EcN","Direct cytotoxicity",1),
("K-12 MG1655","Direct cytotoxicity",1),("K-12 DH5α","Immune activation",1),
("Unspecified E. coli","Payload delivery",1),
("Payload delivery","Checkpoint nanobody",2),
("Payload delivery","Checkpoint nanobody / cytokine",1),
("Direct cytotoxicity","Pro-apoptotic peptide",1),
("Direct cytotoxicity","Pore-forming cytotoxin",1),
("Immune activation","STING agonist",1),
("Immune activation","Surface-displayed cytokine",1),
("Tumor metabolic remodeling","Metabolite",1)]
left=["EcN","K-12 MG1655","K-12 DH5α","Unspecified E. coli"]
middle=["Payload delivery","Direct cytotoxicity","Immune activation","Tumor metabolic remodeling"]
right=["Checkpoint nanobody","Checkpoint nanobody / cytokine","Pro-apoptotic peptide",
       "Pore-forming cytotoxin","STING agonist","Surface-displayed cytokine","Metabolite"]
pos={}
for i,n in enumerate(left): pos[n]=(0,3-i)
for i,n in enumerate(middle): pos[n]=(1.8,3-i)
for i,n in enumerate(right): pos[n]=(3.8,6-i)
fig,ax=plt.subplots(figsize=(15,8))
for a,b,w in edges:
    x1,y1=pos[a]; x2,y2=pos[b]
    ax.annotate("",xy=(x2-0.48,y2),xytext=(x1+0.48,y1),
                arrowprops=dict(arrowstyle="->",lw=0.8+0.35*w,shrinkA=2,shrinkB=2,
                                connectionstyle="arc3,rad=0.04",alpha=0.65))
for n,(x,y) in pos.items():
    ax.text(x,y,n,ha="center",va="center",fontsize=9,
            bbox=dict(boxstyle="round,pad=0.45",facecolor="white",edgecolor="black",linewidth=0.9))
ax.text(0,4.0,"Chassis",ha="center",fontsize=11,fontweight="bold")
ax.text(1.8,4.0,"Primary strategy",ha="center",fontsize=11,fontweight="bold")
ax.text(3.8,7.0,"Payload class",ha="center",fontsize=11,fontweight="bold")
ax.set_xlim(-0.8,4.7); ax.set_ylim(-0.8,4.5); ax.axis("off")
ax.set_title("Chassis → engineering strategy → therapeutic payload class")
fig.tight_layout(); fig.savefig(OUT/"figure3_strategy_network.png",dpi=300,bbox_inches="tight"); plt.close(fig)
