import matplotlib.pyplot as plt
from db import find_todays_study
import math
from matplotlib import colors as mcolors

def to_min(hhmm):
    h,m = map(int,hhmm.split(":"))
    return h * 60 + m

def value_to_angle(value):
      return 90 - 15 * value

def make_pie(user_id,date):
    
    rows = find_todays_study(user_id,date)
    print(user_id,date,rows)
    sizes,labels,colors = [] ,[] ,[]
    prev = 0
    color_index = 0

    for subject,start,end in rows:
            s,e = to_min(start),to_min(end)
            if s > prev:
                sizes.append(s - prev)
                labels.append("")
                colors.append("linen")
            sizes.append(e - s)
            labels.append(f"{subject}\n{(e-s)/60:.1f}h")
            prev = e
            colors.append(f"C{color_index}")
            color_index +=1

    if prev < 1440:
            sizes.append(1440-prev)
            labels.append("")
            colors.append("linen")

    fig, ax = plt.subplots(figsize = (8,8))
    print(colors)
    ax.pie(sizes, labels=labels,colors = colors,labeldistance=0.6,
        textprops={'color': 'saddlebrown'},
        radius=1,counterclock=False, startangle=90,
        pctdistance=0.85
    )
    for time in [0,3,6,9,12,15,18,21]:
        angle = math.radians(value_to_angle(time))
        ax.text(1.15 * math.cos(angle),1.15 * math.sin(angle),
            str(time),ha='center',va='center',fontsize=10,color="tan")
        print(ax.text)

    fig.savefig("pie.png",bbox_inches = "tight",dpi=150,transparent=True)
    plt.close(fig)
