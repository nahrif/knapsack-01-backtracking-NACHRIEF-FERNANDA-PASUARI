# ==========================================
# HASIL 0/1 KNAPSACK PROBLEM
# Studi Kasus : Pemilihan Peralatan Studio
# ==========================================

def knapsack(weights, profits, capacity):
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Proses Dynamic Programming
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(
                    profits[i-1] + dp[i-1][w - weights[i-1]],
                    dp[i-1][w]
                )
            else:
                dp[i][w] = dp[i-1][w]

    # Menentukan item terpilih
    w = capacity
    selected_items = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(i)
            w -= weights[i-1]

    return dp[n][capacity], selected_items


# ------------------------------
# Data Studi Kasus
# ------------------------------
items = [
    "Kamera Mirrorless",
    "Lensa Telephoto",
    "Tripod Karbon",
    "Lighting Softbox",
    "Audio Recorder",
    "Drone Kamera",
    "Monitor Preview",
    "Stabilizer Gimbal",
    "Laptop Editing",
    "Power Bank Station"
]

weights = [7, 9, 6, 10, 5, 12, 11, 8, 14, 13]
profits = [18, 22, 15, 25, 14, 30, 28, 20, 35, 32]

capacity = 65

# Menjalankan program
max_profit, selected_index = knapsack(weights, profits, capacity)

selected_items = [items[i-1] for i in selected_index]
total_weight = sum(weights[i-1] for i in selected_index)
remaining_capacity = capacity - total_weight

# ------------------------------
# OUTPUT PROGRAM (UNTUK SCREENSHOT)
# ------------------------------
print("=" * 45)
print("HASIL 0/1 KNAPSACK PROBLEM")
print("Studi Kasus : Pemilihan Peralatan Studio")
print("=" * 45)
print(f"Kapasitas gudang maksimum : {capacity} kg")
print(f"Nilai manfaat maksimum   : {max_profit}")
print(f"Item terpilih            : {selected_items}")
print(f"Total kapasitas digunakan: {total_weight} kg")
print(f"Sisa kapasitas gudang    : {remaining_capacity} kg")
print("=" * 45)
