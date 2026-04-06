import pandas as pd

df = pd.read_csv("lab7/diem_sinhvien.csv")

df["DiemTB"] = 0.2 * df["DiemQT"] + 0.3 * df["DiemGK"] + 0.5 * df["DiemCK"]

print(df[["MaSV", "HoTen", "DiemTB"]].head())