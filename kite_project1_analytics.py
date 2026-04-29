"""
Kite Logistics Canada -- Project 1
Incoterms & Modal Split Analysis: Agricultural Fertilizers
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1698
rng=np.random.default_rng(SEED)

incoterms=["CIF","FOB","DAP","FCA","EXW"]
shares=np.array([31,25,19,15,10],dtype=float)
colors=[NAVY,TEAL,AMBER,RED,SLATE]

months=np.arange(1,25)
fca_start=11.0; fca_end=24.3
fca_trend=fca_start+(fca_end-fca_start)*(months-1)/23
fca_series=(fca_trend+rng.normal(0,1.0,24)).clip(5)

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY)
ax1.pie(shares,labels=incoterms,colors=colors,autopct="%1.0f%%",
        startangle=140,textprops={"fontsize":9})
ax1.set_title("Incoterms Distribution -- Agricultural Fertilizers",color=NAVY,fontweight="bold",fontsize=10)

ax2.set_facecolor(LGREY)
ax2.plot(months,fca_series,color=TEAL,linewidth=2,marker="o",markersize=3)
ax2.set_title("FCA Share Trend (Monthly %)",color=NAVY,fontweight="bold",fontsize=10)
ax2.set_xlabel("Month",color=SLATE); ax2.set_ylabel("FCA Share (%)",color=SLATE)
ax2.axhline(fca_start,color=RED,linestyle="--",linewidth=1,label=f"Start {fca_start}%")
ax2.axhline(fca_end,color=AMBER,linestyle="--",linewidth=1,label=f"End {fca_end}%")
ax2.legend(fontsize=8)

plt.suptitle("Kite Logistics Canada -- Incoterms & Modal Split: Agricultural Fertilizers",
             color=NAVY,fontweight="bold",fontsize=11,y=1.01)
plt.tight_layout()
plt.savefig("chart_p1.png",dpi=150,bbox_inches="tight")
plt.close()
print("chart_p1.png saved.")
