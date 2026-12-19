"""이상치를 찾는 세 가지 함수. 살펴볼 자리가 참인 Series를 돌려준다."""


def z_flag(s, k=3):
    return ((s - s.mean()) / s.std()).abs() > k              # 평균에서 떨어진 정도


def iqr_flag(s, k=1.5):
    q1, q3 = s.quantile([0.25, 0.75])
    return (s < q1 - k * (q3 - q1)) | (s > q3 + k * (q3 - q1))   # 두 경계의 바깥


def mad_flag(s, k=3.5):
    mid = s.median()
    return (0.6745 * (s - mid) / (s - mid).abs().median()).abs() > k   # 중앙값에서 떨어진 정도
