import tkinter as tk

class Coffee:
    def __init__(self):
        # 1) 속성(Properties) 정의[cite: 1]
        self.total_amount = 10            # 자판기가 가지고 있는 총 커피 개수 (EX: 10개)
        self.total_amount_price = 5000    # 자판기가 가지고 있는 총 금액 (EX: 5000원)
        self.coffee_price = 300           # 커피 한 개의 가격 (EX: 300원)

        self.put_price = 0                # 사용자가 넣은 돈
        self.req_coffee_nums = 0          # 원하는 커피 개수

        self.remaining_price = 0          # 돌려줄 금액 (거스름돈)
        self.remaining_coffee_nums = 0    # 돌려줄(제공할) 커피 개수

    def requtest(self, put_price=None, req_coffee_nums=None):
        """사용자로부터 돈과 원하는 커피 개수를 입력 받는 동작 (GUI 및 콘솔 겸용)"""
        if put_price is None or req_coffee_nums is None:
            self.put_price = int(input("돈을 넣어주세요: "))
            self.req_coffee_nums = int(input("원하는 커피 개수를 입력하세요: "))
        else:
            self.put_price = put_price
            self.req_coffee_nums = req_coffee_nums
        return self.put_price, self.req_coffee_nums

    def check_amount(self):
        """현재 자판기에 남은 돈과 남아 있는 커피 개수 점검"""
        has_coffee = self.total_amount > 0
        has_money = self.total_amount_price >= 0
        return has_coffee, has_money

    def info(self):
        """자판기에 남은 돈과 남아 있는 커피 개수 출력"""
        status_text = (
            f"남은 재고: {self.total_amount}잔  |  "
            f"보유 잔돈: {self.total_amount_price:,}원  |  "
            f"1잔 {self.coffee_price}원"
        )
        print(f"[자판기 상태] {status_text}")
        return status_text

    def get(self, put_price, req_coffee_nums):
        """커피를 뽑는 동작 (요구사항의 3가지 분기 로직 구현)"""
        self.requtest(put_price, req_coffee_nums)
        self.remaining_price = 0
        self.remaining_coffee_nums = 0

        if req_coffee_nums <= 0:
            return "FAIL", "적어도 1잔 이상의 커피를 선택해주세요.", "#F87171"

        if self.total_amount <= 0:
            self.remaining_price = put_price
            return "FAIL", f"커피가 모두 품절되었습니다. {put_price:,}원이 반환됩니다.", "#F87171"

        total_required_price = req_coffee_nums * self.coffee_price

        # 3) 동작 정의 구현[cite: 1]
        # Case 1: 돈을 충분히 넣은 경우 (EX: 700원, 2개 요청 / 600원, 2개 요청)[cite: 1]
        if put_price >= total_required_price:
            # 실제 제공 가능한 커피 수 (재고 한도 내)
            give_cups = min(req_coffee_nums, self.total_amount)
            used_money = give_cups * self.coffee_price
            change = put_price - used_money

            # 거스름돈이 있는 경우 자판기 보유 금액에서 차감[cite: 1]
            if change > 0:
                if self.total_amount_price < change:
                    self.remaining_price = put_price
                    return "FAIL", "자판기 내 거스름돈이 부족하여 구매할 수 없습니다.", "#F87171"
                self.total_amount_price -= change

            self.total_amount -= give_cups
            self.remaining_coffee_nums = give_cups
            self.remaining_price = change

            if give_cups < req_coffee_nums:
                msg = (
                    f"[ PARTIAL ] 재고 부족으로 {give_cups}잔만 제공됩니다.\n"
                    f"거스름돈: {self.remaining_price:,}원"
                )
            else:
                msg = (
                    f"[  OK  ] 커피 {self.remaining_coffee_nums}개를 제공합니다.\n"
                    f"거스름돈: {self.remaining_price:,}원"
                )
            return "OK", msg, "#4ADE80"

        # Case 2: 돈을 반 정도 넣은 경우 (1잔 이상 살 수 있지만 요청 수량보다는 부족한 경우, EX: 500원, 2개 요청)[cite: 1]
        elif put_price >= self.coffee_price:
            affordable_cups = put_price // self.coffee_price
            give_cups = min(affordable_cups, self.total_amount)
            used_money = give_cups * self.coffee_price
            change = put_price - used_money

            # 거스름돈이 있는 경우 자판기 보유 금액에서 차감[cite: 1]
            if change > 0:
                if self.total_amount_price < change:
                    self.remaining_price = put_price
                    return "FAIL", "자판기 내 거스름돈이 부족하여 구매할 수 없습니다.", "#F87171"
                self.total_amount_price -= change

            self.total_amount -= give_cups
            self.remaining_coffee_nums = give_cups
            self.remaining_price = change

            msg = (
                f"[ PARTIAL ] 금액이 일부 부족하여 커피 {self.remaining_coffee_nums}개만 제공합니다.\n"
                f"거스름돈: {self.remaining_price:,}원"
            )
            return "PARTIAL", msg, "#FBBF24"

        # Case 3: 돈을 불충분하게 넣은 경우 (1잔 가격 미만, EX: 200원, 2개 요청)[cite: 1]
        else:
            # 사용자가 입력한 전체가 거스름돈이 됨[cite: 1]
            self.remaining_coffee_nums = 0
            self.remaining_price = put_price
            msg = (
                f"[ FAIL ] 금액이 부족합니다. (1잔 {self.coffee_price}원)\n"
                f"투입하신 {self.remaining_price:,}원 전액이 반환됩니다."
            )
            return "FAIL", msg, "#F87171"


class CoffeeMachineGUI:
    def __init__(self, root):
        self.root = root
        self.machine = Coffee()  # Coffee 클래스 인스턴스 생성
        self.inserted_money = 0  # GUI 상에 현재 투입되어 대기 중인 금액

        self.setup_ui()

    def setup_ui(self):
        self.root.title("PREMIUM COFFEE VENDING MACHINE")
        self.root.geometry("480x650")
        self.root.configure(bg="#2C1E16")
        self.root.resizable(False, False)

        # 1. 상단 간판 (헤더)
        header_frame = tk.Frame(self.root, bg="#4A2E1B", bd=4, relief="raised")
        header_frame.pack(fill="x", padx=15, pady=(15, 8))

        tk.Label(
            header_frame, text="☕ SMART COFFEE VENDING MACHINE",
            font=("Sans", 13, "bold"), bg="#4A2E1B", fg="#FDE68A"
        ).pack(pady=(8, 2))

        self.label_status = tk.Label(
            header_frame, text=self.machine.info(),
            font=("Sans", 9, "bold"), bg="#4A2E1B", fg="#FFFFFF"
        )
        self.label_status.pack(pady=(0, 8))

        # 2. 디지털 안내 전광판 (LCD 디스플레이)
        lcd_frame = tk.Frame(self.root, bg="#0F172A", bd=4, relief="sunken")
        lcd_frame.pack(fill="x", padx=15, pady=6)

        self.label_msg = tk.Label(
            lcd_frame,
            text="동전을 투입한 뒤 원하시는 커피 버튼을 눌러주세요.",
            font=("Sans", 10, "bold"), bg="#0F172A", fg="#38BDF8",
            height=2, justify="center"
        )
        self.label_msg.pack(pady=6, padx=5)

        # 3. 메뉴 진열부 (커피 선택 버튼 패널)
        menu_frame = tk.LabelFrame(
            self.root, text=" [ 1. 커피 메뉴 선택 (클릭 시 즉시 추출) ] ",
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
                command=lambda c=cnt: self.on_select_coffee(c)
            )
            btn.grid(row=0, column=idx, padx=10, pady=12)

        # 4. 동전/지폐 투입구 및 잔액 표시부
        coin_frame = tk.LabelFrame(
            self.root, text=" [ 2. 동전 / 지폐 투입구 ] ",
            font=("Sans", 10, "bold"), bg="#3E2723", fg="#FCD34D", bd=3, relief="groove"
        )
        coin_frame.pack(fill="x", padx=15, pady=8)

        money_display_row = tk.Frame(coin_frame, bg="#3E2723")
        money_display_row.pack(fill="x", padx=10, pady=(8, 4))

        tk.Label(
            money_display_row, text="현재 투입 금액 :",
            font=("Sans", 10, "bold"), bg="#3E2723", fg="#E5E7EB"
        ).pack(side="left")

        self.label_money_lcd = tk.Label(
            money_display_row, text="0 원", width=12,
            font=("Sans", 12, "bold"), bg="#111827", fg="#4ADE80",
            relief="sunken", bd=3, anchor="e", padx=8
        )
        self.label_money_lcd.pack(side="left", padx=8)

        btn_return = tk.Button(
            money_display_row, text="거스름돈 반환",
            font=("Sans", 9, "bold"), bg="#DC2626", fg="white",
            activebackground="#991B1B", relief="raised", bd=2,
            command=self.on_return_change
        )
        btn_return.pack(side="right")

        coin_btn_row = tk.Frame(coin_frame, bg="#3E2723")
        coin_btn_row.pack(pady=(4, 10))

        for coin in [100, 300, 500, 1000]:
            tk.Button(
                coin_btn_row, text=f"+{coin}원", width=8, height=2,
                font=("Sans", 9, "bold"), bg="#4B5563", fg="white",
                activebackground="#374151", relief="raised", bd=2,
                command=lambda a=coin: self.on_insert_coin(a)
            ).pack(side="left", padx=6)

        # 5. 하단 커피 배출구 (Dispenser)
        dispenser_frame = tk.LabelFrame(
            self.root, text=" [ PUSH - 커피 나오는 곳 ] ",
            font=("Sans", 10, "bold"), bg="#1F2937", fg="#9CA3AF", bd=4, relief="sunken"
        )
        dispenser_frame.pack(fill="both", expand=True, padx=15, pady=(8, 15))

        self.label_dispenser = tk.Label(
            dispenser_frame, text="배출구가 비어 있습니다.",
            font=("Sans", 11, "bold"), bg="#111827", fg="#FBBF24",
            relief="sunken", bd=3
        )
        self.label_dispenser.pack(fill="both", expand=True, padx=10, pady=10)

    def on_insert_coin(self, amount):
        """동전/지폐 투입 버튼 클릭 이벤트"""
        self.inserted_money += amount
        self.label_money_lcd.config(text=f"{self.inserted_money:,} 원")
        self.label_msg.config(
            text=f"[ INFO ] {amount:,}원이 투입되었습니다. 커피 버튼을 눌러주세요.",
            fg="#A3E635"
        )

    def on_return_change(self):
        """반환 레버 클릭 이벤트"""
        if self.inserted_money > 0:
            returned = self.inserted_money
            self.inserted_money = 0
            self.label_money_lcd.config(text="0 원")
            self.label_msg.config(text=f"[ RETURN ] 거스름돈 {returned:,}원이 반환되었습니다.", fg="#38BDF8")
            self.label_dispenser.config(text=f"💰 반환구: {returned:,}원 반환됨")
        else:
            self.label_msg.config(text="[ FAIL ] 반환할 금액이 없습니다.", fg="#F87171")

    def on_select_coffee(self, count):
        """커피 선택 버튼 클릭 시 Coffee.get() 메소드 호출"""
        status, msg, color = self.machine.get(self.inserted_money, count)

        # 동작 정의에 따라 거래 완료 후 투입 금액은 정산(0원 초기화)되고 거스름돈은 반환됨[cite: 1]
        self.inserted_money = 0
        self.label_money_lcd.config(text="0 원")
        self.label_msg.config(text=msg, fg=color)

        # 자판기 상태 표시줄 갱신
        has_coffee, _ = self.machine.check_amount()
        if not has_coffee:
            self.label_status.config(text="SOLD OUT (재고 소진)", fg="#F87171")
        else:
            self.label_status.config(text=self.machine.info(), fg="#FFFFFF")

        # 배출구 그래픽 연출
        if status in ("OK", "PARTIAL"):
            cups = "☕ " * self.machine.remaining_coffee_nums
            self.label_dispenser.config(
                text=f"{cups}\n커피 {self.machine.remaining_coffee_nums}잔 추출 완료!\n"
                     f"💰 거스름돈 반환: {self.machine.remaining_price:,}원"
            )
        else:
            self.label_dispenser.config(
                text=f"🚫 추출 실패\n💰 반환된 금액: {self.machine.remaining_price:,}원"
            )