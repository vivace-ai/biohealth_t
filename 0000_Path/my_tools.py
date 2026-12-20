def bmi(weight, height):
    """kg과 cm를 받아 체질량지수를 돌려준다."""
    return weight / (height / 100) ** 2
