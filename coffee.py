import tkinter as tk

# === 기존 핵심 데이터 유지 ===
coffee = 5
price = 300
inserted_money = 0  # 현재 투입된 금액
selected_count = 1  # 선택된 커피 잔 수


def insert_coin(amount):
    """동전/지폐 투입 버튼 클릭 시 금액 누적"""
    global inserted_money
    inserted_money += amount
    label_money_lcd.config(text=f"{inserted_money:,} 원")
    label_msg.config(text=f"[ INFO ] {amount}원이 투입되었습니다. 커피 버튼을 눌러주세요.", fg="#A3E635")


def return_change():
    """반환 레버 클릭 시 투입 금액 초기화"""
    global inserted_money
    if inserted_money > 0:
        returned = inserted_money
        inserted_money = 0
        label_money_lcd.config(text="0 원")
        label_msg.config(text=f"[ RETURN ] 거스름돈 {returned:,}원이 반환되었습니다.", fg="#38BDF8")
        label_dispenser.config(text=f"💰 반환구: {returned:,}원 반환됨")
    else:
        label_msg.config(text="[ FAIL ] 반환할 금액이 없습니다.", fg="#F87171")


def select_and_buy(count):
    """커피 선택 버튼을 누르면 기존 로직으로 구매 판정 실행"""
    global coffee, inserted_money, selected_count
    selected_count = count
    money = inserted_money

    # === 작성하신 기존 코드의 if / elif / else 구조 그대로 유지 ===
    if money < price:
        label_msg.config(text='[ FAIL ] 돈이 부족합니다. 커피는 한잔에 300원입니다.', fg='#F87171')
        label_dispenser.config(text="🚫 금액 부족 (동전을 투입하세요)")
    else:
        if count <= 0:
            label_msg.config(text='[ FAIL ] 적어도 한 개의 커피 개수를 입력하세요.', fg='#F87171')
        elif coffee < count:
            label_msg.config(text=f'[ FAIL ] 자판기 내 커피가 부족합니다. 남은 커피 {coffee}개', fg='#F87171')
            label_dispenser.config(text="🚫 재고 부족")
        else:
            if money < count * price:
                label_msg.config(text='[ FAIL ] 돈이 부족합니다. 커피는 한잔에 300원입니다.', fg='#F87171')
                label_dispenser.config(text=f"🚫 총 {count * price}원이 필요합니다")
            else:
                money -= count * price
                coffee -= count
                inserted_money = money  # 남은 잔액을 자판기 투입 금액에 반영

                # LCD 및 상태창 업데이트
                label_money_lcd.config(text=f"{inserted_money:,} 원")
                label_status.config(text=f"남은 재고: {coffee}잔  |  1잔 {price}원")
                label_msg.config(
                    text=f'[  OK  ] 커피 {count}개를 제공합니다.\n거스름돈 : {money}원 (남은 커피 : {coffee}개)',
                    fg='#4ADE80'
                )
                # 배출구 그래픽 연출
                cups = "☕ " * count
                label_dispenser.config(text=f"{cups}\n커피 {count}잔이 나왔습니다! (잔액: {money}원)")

                # 품절 시 버튼 비활성화
                if coffee == 0:
                    label_status.config(text="SOLD OUT (재고 소진)", fg="#F87171")


# === Tkinter 창(GUI) 자판기 외형 설정 ===
window = tk.Tk()
window.title("PREMIUM COFFEE VENDING MACHINE")
window.geometry("460x640")
window.configure(bg="#2C1E16")  # 자판기 외벽 (다크 브라운)
window.resizable(False, False)

# 1. 상단 간판 (헤더)
header_frame = tk.Frame(window, bg="#4A2E1B", bd=4, relief="raised")
header_frame.pack(fill="x", padx=15, pady=(15, 8))

tk.Label(
    header_frame, text="☕ SMART COFFEE VENDING MACHINE",
    font=("Sans", 13, "bold"), bg="#4A2E1B", fg="#FDE68A"
).pack(pady=(8, 2))

label_status = tk.Label(
    header_frame, text=f"남은 재고: {coffee}잔  |  1잔 {price}원",
    font=("Sans", 10, "bold"), bg="#4A2E1B", fg="#FFFFFF"
)
label_status.pack(pady=(0, 8))

# 2. 디지털 안내 전광판 (LCD 디스플레이)
lcd_frame = tk.Frame(window, bg="#0F172A", bd=4, relief="sunken")
lcd_frame.pack(fill="x", padx=15, pady=6)

label_msg = tk.Label(
    lcd_frame,
    text="동전을 투입한 뒤 원하시는 커피 버튼을 눌러주세요.",
    font=("Sans", 10, "bold"), bg="#0F172A", fg="#38BDF8",
    height=2, justify="center"
)
label_msg.pack(pady=6, padx=5)

# 3. 메뉴 진열부 (커피 선택 버튼 패널)
menu_frame = tk.LabelFrame(
    window, text=" [ 1. 커피 메뉴 선택 (클릭 시 즉시 추출) ] ",
    font=("Sans", 10, "bold"), bg="#3E2723", fg="#FCD34D", bd=3, relief="groove"
)
menu_frame.pack(fill="x", padx=15, pady=8)

menu_items = [
    ("☕ 아메리카노 1잔\n(300원)", 1),
    ("☕☕ 아메리카노 2잔\n(600원)", 2),
    ("☕☕☕ 아메리카노 3잔\n(900원)", 3),
]

for idx, (text, cnt) in enumerate(menu_items):
    btn = tk.Button(
        menu_frame, text=text, width=13, height=3,
        font=("Sans", 9, "bold"), bg="#D97706", fg="white",
        activebackground="#B45309", activeforeground="white",
        relief="raised", bd=3, cursor="hand2",
        command=lambda c=cnt: select_and_buy(c)
    )
    btn.grid(row=0, column=idx, padx=8, pady=12)

# 4. 동전/지폐 투입구 및 잔액 표시부
coin_frame = tk.LabelFrame(
    window, text=" [ 2. 동전 / 지폐 투입구 ] ",
    font=("Sans", 10, "bold"), bg="#3E2723", fg="#FCD34D", bd=3, relief="groove"
)
coin_frame.pack(fill="x", padx=15, pady=8)

# 현재 투입 금액 LCD 창
money_display_row = tk.Frame(coin_frame, bg="#3E2723")
money_display_row.pack(fill="x", padx=10, pady=(8, 4))

tk.Label(
    money_display_row, text="현재 투입 금액 :",
    font=("Sans", 10, "bold"), bg="#3E2723", fg="#E5E7EB"
).pack(side="left")

label_money_lcd = tk.Label(
    money_display_row, text="0 원", width=12,
    font=("Sans", 12, "bold"), bg="#111827", fg="#4ADE80",
    relief="sunken", bd=3, anchor="e", padx=8
)
label_money_lcd.pack(side="left", padx=8)

btn_return = tk.Button(
    money_display_row, text="거스름돈 반환",
    font=("Sans", 9, "bold"), bg="#DC2626", fg="white",
    activebackground="#991B1B", relief="raised", bd=2,
    command=return_change
)
btn_return.pack(side="right")

# 동전 투입 버튼들
coin_btn_row = tk.Frame(coin_frame, bg="#3E2723")
coin_btn_row.pack(pady=(4, 10))

for coin in [100, 300, 500, 1000]:
    tk.Button(
        coin_btn_row, text=f"+{coin}원", width=8, height=2,
        font=("Sans", 9, "bold"), bg="#4B5563", fg="white",
        activebackground="#374151", relief="raised", bd=2,
        command=lambda a=coin: insert_coin(a)
    ).pack(side="left", padx=5)

# 5. 하단 커피 배출구 (Dispenser)
dispenser_frame = tk.LabelFrame(
    window, text=" [ PUSH - 커피 나오는 곳 ] ",
    font=("Sans", 10, "bold"), bg="#1F2937", fg="#9CA3AF", bd=4, relief="sunken"
)
dispenser_frame.pack(fill="both", expand=True, padx=15, pady=(8, 15))

label_dispenser = tk.Label(
    dispenser_frame, text="배출구가 비어 있습니다.",
    font=("Sans", 11, "bold"), bg="#111827", fg="#FBBF24",
    relief="sunken", bd=3
)
label_dispenser.pack(fill="both", expand=True, padx=10, pady=10)

window.mainloop()



#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................
#..........................................................................................................