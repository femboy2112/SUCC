"""Display finite marked-word projections. Floating point is display only."""
from pathlib import Path
from itertools import product
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import fractal as f

def render(path):
    fig,axs=plt.subplots(1,3,figsize=(15,5),facecolor="#101923",constrained_layout=True)
    palette={-1:"#50d5c1",0:"#f5d76e",1:"#d69cff"}
    for ax,n in zip(axs,[3,5,7]):
        ax.set_facecolor("#101923")
        pts={s:([],[]) for s in palette}
        for w in product(range(1,5),repeat=n):
            x,y,E=f.plot_projection(w)
            s=(E>0)-(E<0)
            pts[s][0].append(float(x));pts[s][1].append(float(y))
        for s,(xx,yy) in pts.items():
            ax.scatter(xx,yy,s={3:13,5:3.4,7:0.8}[n],c=palette[s],alpha=.8 if n<7 else .6,
                       linewidths=0,rasterized=True)
        ax.set_xlim(0,1);ax.set_ylim(0,1);ax.set_aspect("equal")
        ax.set_title(f"{n} odd steps · {4**n:,} words",color="#eef3f7",fontsize=13,pad=12)
        ax.set_xlabel("Binary source digits →",color="#c0d0de",fontsize=10)
        ax.tick_params(colors="#9fb3c5",labelsize=8)
        for side in ax.spines.values():side.set_color("#536779")
        ax.grid(alpha=.12,color="#a4b4c4")
    axs[0].set_ylabel("Ternary terminal digits →",color="#c0d0de",fontsize=10)
    fig.suptitle("COLLATZ · MARKED ADELIC WORD PROJECTION",fontsize=20,fontweight="bold",color="#eef3f7")
    fig.legend(handles=[Line2D([0],[0],marker='o',linestyle='',color=palette[s],label=l,markersize=6)
                         for s,l in [(-1,"Below vacuum"),(0,"Vacuum"),(1,"Above vacuum")]],
               loc="outside lower center",ncols=3,frameon=False,labelcolor="#d9e5ed",fontsize=10)
    fig.savefig(path,dpi=180,facecolor=fig.get_facecolor(),metadata={"Title":"Finite marked adelic Collatz projection"})
    plt.close(fig)

if __name__=="__main__":render(Path(__file__).resolve().parent/"fractal.png")
