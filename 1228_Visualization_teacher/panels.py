"""7교시의 네 칸을 그리는 함수. 실습 문제를 먼저 풀어 본 다음에 연다."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from plot_style import COLORS, use_korean

use_korean()                                               # 그래프에 한글이 나오게 한다
df = pd.read_csv("data/checkup_clean.csv")                 # 정리를 마친 건강검진 자료
df["BMI"] = df["몸무게"] / (df["키"] / 100) ** 2           # 체질량지수 (kg/m²)
df["고혈압"] = (df["수축기혈압"] >= 140) | (df["이완기혈압"] >= 90)
df["연령대"] = pd.cut(df["나이"], [0, 40, 60, 200], right=False,
                     labels=["40세 미만", "40~59세", "60세 이상"])   # 왼쪽 끝을 포함한다


def boot_ci(x, rng, n=2000):
    """평균의 95% 신뢰구간을 부트스트랩으로 구한다"""
    x = np.asarray(x, dtype=float)
    pick = rng.integers(0, len(x), (n, len(x)))            # 되풀이 x 사람, 중복 허용
    return np.percentile(x[pick].mean(axis=1), [2.5, 97.5])


def panel_a(ax):
    """성별 수축기혈압의 분포"""
    for s in ["남", "여"]:
        x = df.loc[df["성별"] == s, "수축기혈압"]
        ax.hist(x, bins=np.arange(76, 168, 4), alpha=0.5, color=COLORS[s], label=f"{s} ({len(x)}명)")
    ax.axvline(140, color=COLORS["강조"], linestyle="--")    # 고혈압의 기준
    ax.set(xlabel="수축기혈압 (mmHg)", ylabel="사람 수")
    ax.legend(frameon=False)


def panel_b(ax, rng):
    """연령대별 수축기혈압"""
    groups = [g["수축기혈압"] for _, g in df.groupby("연령대", observed=True)]
    names = [f"{k}\n({len(g)}명)" for k, g in df.groupby("연령대", observed=True)]
    for i, g in enumerate(groups):                          # 점을 먼저 그리고 상자를 얹는다
        ax.scatter(i + rng.uniform(-0.28, 0.28, len(g)), g, s=4, alpha=0.25, color=COLORS["보조"])
    ax.boxplot(groups, positions=range(3), widths=0.4, showfliers=False,
               medianprops={"color": COLORS["강조"], "linewidth": 2.5})
    ax.set_xticks(range(3), names)
    ax.set_ylabel("수축기혈압 (mmHg)")


def panel_c(ax):
    """BMI와 수축기혈압의 관계"""
    for s in ["남", "여"]:
        g = df[df["성별"] == s]
        slope, start = np.polyfit(g["BMI"], g["수축기혈압"], 1)
        ends = np.array([g["BMI"].min(), g["BMI"].max()])   # 자료가 있는 범위에서만
        ax.scatter(g["BMI"], g["수축기혈압"], s=5, alpha=0.25, color=COLORS[s])
        ax.plot(ends, slope * ends + start, color=COLORS[s], linewidth=2.5, label=s)
    ax.set(xlabel="BMI (kg/m²)", ylabel="수축기혈압 (mmHg)")
    ax.legend(frameon=False)


def panel_d(ax, rng):
    """지역별 고혈압 비율과 95% 신뢰구간"""
    order = df.groupby("지역")["고혈압"].mean().sort_values().index
    label = []
    for i, r in enumerate(order):
        x = df.loc[df["지역"] == r, "고혈압"]
        low, high = boot_ci(x, rng) * 100                   # 비율을 %로 바꾼다
        ax.plot([low, high], [i, i], color=COLORS["구간"], linewidth=2.5)
        ax.plot(x.mean() * 100, i, "o", markersize=8, color=COLORS["구간"])
        label.append(f"{r} ({len(x)}명)")
    ax.axvline(df["고혈압"].mean() * 100, color=COLORS["보조"], linestyle=":")   # 전체 비율
    ax.set_yticks(range(len(order)), label)
    ax.set_xlabel("고혈압 비율 (%)과 95% 신뢰구간")


def draw_all():
    """네 칸을 한 그림으로 묶어 돌려준다"""
    plt.rcParams["font.size"] = 11                         # 모든 글자의 기본 크기
    rng = np.random.default_rng(24)                        # 실행할 때마다 같은 그림이 나오게 한다
    fig, ax = plt.subplots(2, 2, figsize=(11, 8))
    panel_a(ax[0, 0])
    panel_b(ax[0, 1], rng)
    panel_c(ax[1, 0])
    panel_d(ax[1, 1], rng)
    for a, name in zip(ax.flat, "ABCD"):                   # 칸마다 이름을 적는다
        a.text(-0.12, 1.03, name, transform=a.transAxes, fontsize=16, fontweight="bold")
    fig.tight_layout()
    return fig
