"""논문용 Table 1을 만드는 함수."""
import numpy as np
import pandas as pd


def smd(a, b):
    """두 집단의 차이를 표준편차의 몇 배인지로 나타낸다."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if set(np.unique(np.r_[a, b])) <= {0, 1}:              # 값이 0과 1뿐이면 비율이다
        va, vb = a.mean() * (1 - a.mean()), b.mean() * (1 - b.mean())
    else:
        va, vb = a.var(ddof=1), b.var(ddof=1)
    return (a.mean() - b.mean()) / np.sqrt((va + vb) / 2)


def table_one(groups, items):
    """groups는 {이름: 표} 두 개, items는 (항목, 단위나 조건, 요약 방법)의 목록이다."""
    rows = []
    for name, how, kind in items:
        row, values = {}, []
        for label, g in groups.items():
            x = how(g) if kind == "명" else g[name]         # 범주는 조건을 적용한다
            values.append(x)
            if kind == "명":
                text = f"{x.sum()} ({x.mean() * 100:.1f})"
            elif kind == "중앙값":
                q1, q2, q3 = x.quantile([0.25, 0.5, 0.75])
                text = f"{q2:.0f} ({q1:.0f}~{q3:.0f})"
            else:
                text = f"{x.mean():.1f} ({x.std():.1f})"
            row[f"{label} ({len(g)}명)"] = text
        title = {"명": f"{name}, 명 (%)", "중앙값": f"{name} ({how}), 중앙값 (사분위수)",
                 "평균": f"{name} ({how}), 평균 (표준편차)"}[kind]
        rows.append({"항목": title, **row, "SMD": f"{smd(values[1], values[0]):.2f}"})   # 뒤 집단 - 앞 집단
    return pd.DataFrame(rows)
