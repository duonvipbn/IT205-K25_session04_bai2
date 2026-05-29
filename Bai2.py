total_revenue = 0
revenue_avg_per_day = 0
total_day_revenue_target = 0
revenue_target = 5000000

for i in range(1, 7+1):
    p_revenue = int(input(f"Nhap doanh thu Ngay {i}: "))
    total_revenue += p_revenue
    if p_revenue >= revenue_target:
        total_day_revenue_target += 1

print("")
print("Bao cao danh thu")
print(f"Tong doanh thu ca nhan: {total_revenue} VND")
print(f"Doanh thu trung binh moi ngay: {total_revenue/7} VND")
print(f"So ngay dat doanh thu muc tieu (>= {revenue_target:,} VND): {total_day_revenue_target} ngay")

