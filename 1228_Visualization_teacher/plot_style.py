"""한글 글꼴과, 하루 동안 같은 뜻으로 쓰는 색을 한곳에 모았다."""
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 같은 뜻에는 언제나 같은 색을 쓴다
COLORS = {"남": "#2F7DD1", "여": "#E08A1E", "강조": "#C42A5C", "보조": "#5A6675",
          "결과": "#1E9E57", "구간": "#6A3FC0"}


def use_korean():
    """컴퓨터에 있는 한글 글꼴을 찾아 그래프의 기본 글꼴로 정한다."""
    installed = {f.name for f in font_manager.fontManager.ttflist}   # 설치된 글꼴의 이름
    for name in ["Malgun Gothic", "Apple SD Gothic Neo", "AppleGothic",
                 "NanumGothic", "Noto Sans CJK KR", "Noto Sans CJK JP"]:
        if name in installed:
            plt.rcParams["font.family"] = name
            break
    else:
        print("한글 글꼴을 찾지 못했습니다. 나눔고딕을 설치한 뒤 커널을 다시 시작합니다.")
    plt.rcParams["axes.unicode_minus"] = False                       # 음수 기호가 깨지지 않게 한다
    plt.rcParams["axes.spines.top"] = False                          # 위와 오른쪽 테두리는 쓰지 않는다
    plt.rcParams["axes.spines.right"] = False
