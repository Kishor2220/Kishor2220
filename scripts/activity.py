"""Draw the public GitHub calendar using only Python's standard library."""
import datetime as dt
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

QUERY = """query {
  user(login:"Kishor2220") {
    repositories(privacy:PUBLIC,ownerAffiliations:[OWNER],isFork:false) {totalCount}
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays {date contributionCount} }
      }
    }
  }
}"""

def draw(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    days = [day for week in weeks for day in week["contributionDays"]]
    active = sum(d["contributionCount"] > 0 for d in days)
    if len(weeks) < 50 or not active:
        raise ValueError("Calendar missing or empty")
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="244" viewBox="0 0 1000 244" font-family="Arial,sans-serif">',
           '<rect width="1000" height="244" rx="16" fill="#0c1c2f"/>']
    metrics = [(cal["totalContributions"],"contributions"),(active,"active days"),(user["repositories"]["totalCount"],"public repos • no forks")]
    for x,(n,label) in zip((32,352,644),metrics):
        out.append(f'<text x="{x}" y="48" font-size="22" fill="#ceddeb"><tspan font-size="30" font-weight="700" fill="#69f5ce">{n}</tspan>  {label}</text>')
    coords=[]
    for i,week in enumerate(weeks):
        for day in week["contributionDays"]:
            date = dt.date.fromisoformat(day["date"])
            n=day["contributionCount"]
            x=36+i*17.75
            y=73+((date.weekday()+1)%7)*17
            color=["#203348","#14665d","#15937a","#42cdaa","#80f7d1"][sum(n>=b for b in [1,3,6,10])]
            out.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{color}"><title>{date}: {n}</title></rect>')
            if n: coords.append(f'{x+6.5},{y+6.5}')
    out.append(f'<text x="32" y="222" font-size="17" fill="#9cb4cb">{days[0]["date"]}  —  {days[-1]["date"]}     /     GitHub contribution calendar</text>')
    # Animate a short snake through active cells. Leave the original grid readable.
    if len(coords)>1:
        path="M"+" L".join(coords)
        out.append('<style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style><g class="snake">')
        for i in reversed(range(8)):
            out.append(f'<circle r="{6-i*.42}" fill="{"#fff" if i==0 else "#a78bfa"}" opacity="{1-i*.08}"><animateMotion dur="22s" begin="{i*.07}s" repeatCount="indefinite" path="{path}"/></circle>')
        out.append('</g>')
    return ''.join(out)+'</svg>'

if __name__=="__main__":
    req=Request('https://api.github.com/graphql',data=json.dumps({"query":QUERY}).encode(),
                headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json"})
    with urlopen(req,timeout=30) as response:
        data=json.load(response)
    if data.get("errors"):
        raise RuntimeError([e["message"] for e in data["errors"]])
    Path("assets/activity.svg").write_text(draw(data["data"]["user"]),encoding="utf-8")
