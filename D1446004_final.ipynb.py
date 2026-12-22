# 班級：行銷二乙
# 姓名：陳韋婷
# 學號：D1446004

ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    """計算單筆廣告的 CTR 與 CPA；分母為 0 時回傳 None。"""
    ctr = None if impressions == 0 else clicks / impressions
    cpa = None if orders == 0 else cost / orders
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依序判斷四種投放建議之一。"""
    if impressions == 0:
        return "尚無曝光"
    if ctr is not None and ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    if ctr is not None and ctr >= ctr_min:
        return "觀察轉換"
    return "換素材"


def format_pct(value):
    return "NA" if value is None else f"{value * 100:.2f}%"


def format_num(value):
    return "NA" if value is None else f"{value:.2f}"


def run_test(test_name, dataset, ctr_min, cpa_limit):
    # 每組測試重新初始化名單、分類計數與加總變數
    scale_list = []
    counts = {
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
        "尚無曝光": 0,
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    print(f"=== {test_name} ===")
    print(f"門檻設定：CTR_MIN={ctr_min:.2f}, CPA_LIMIT={cpa_limit}")

    for ad in dataset:
        clean_name = ad["campaign"].strip().lower()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        advice = decide(impressions, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        print(
            f"{clean_name}  "
            f"CTR={format_pct(ctr)}  "
            f"CPA={format_num(cpa)}  "
            f"建議={advice}"
        )

        counts[advice] += 1
        if advice == "加碼":
            scale_list.append(clean_name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

    total_count = len(dataset)
    overall_ctr = None if total_impressions == 0 else total_clicks / total_impressions
    overall_cpa = None if total_orders == 0 else total_cost / total_orders

    print("--- 整體摘要 ---")
    print(
        f"廣告數={total_count} "
        f"（加碼={counts['加碼']}、觀察轉換={counts['觀察轉換']}、"
        f"換素材={counts['換素材']}、尚無曝光={counts['尚無曝光']}）"
    )
    print(f"加碼名單={scale_list}")
    print(
        f"總曝光={total_impressions}、總點擊={total_clicks}、"
        f"總花費={total_cost}、總訂單={total_orders}"
    )
    print(
        f"整體 CTR={format_pct(overall_ctr)}、整體 CPA={format_num(overall_cpa)}"
    )
    print()


# 四組必要測試（皆不修改、不覆寫原始 ads）
run_test("測試一", ads, CTR_MIN, CPA_LIMIT)
run_test("測試二", ads, 0.04, CPA_LIMIT)
run_test("測試三", [ads[2]], CTR_MIN, CPA_LIMIT)
run_test("測試四", [], CTR_MIN, CPA_LIMIT)