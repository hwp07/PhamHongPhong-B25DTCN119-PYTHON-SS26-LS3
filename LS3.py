from abc import ABC, abstractmethod
from tabulate import tabulate

class Champion(ABC):
    """
    Lớp cơ sở trừu tượng cho mọi quân cờ.
    """
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng.
        """
        pass

    def get_combat_power(self):
        """
        Chiến lực = HP + (Skill Damage × 1.5)
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return (self.get_combat_power() + other.get_combat_power())

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return (self.get_combat_power() > other.get_combat_power())

        return NotImplemented
    
class Warrior(Champion):
    """
    Hệ Warrior.
    """

    def __init__(self,champion_id,name,base_hp,base_atk,shield_bonus):
        super().__init__(champion_id,name,base_hp,base_atk)

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2+ self.shield_bonus)
    
class Mage(Champion):
    """
    Hệ Mage.
    """

    def __init__(self,champion_id,name,base_hp,base_atk,ability_power):
        super().__init__(champion_id,name,base_hp,base_atk)

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk* self.ability_power
    
def input_int(message):
    """
    Nhập số nguyên an toàn.
    """
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Vui lòng nhập số nguyên!")


def input_float(message):
    """
    Nhập số thực an toàn.
    """
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

def find_champion(pool, champion_id):
    """
    Tìm quân cờ theo mã.
    """
    for champion in pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion

    return None

def show_champions(pool):
    """
    Hiển thị bể tướng.
    """

    if not pool:
        print("Bể tướng đang trống!")
        return

    data = []

    for champion in pool:
        match champion:
            case Warrior():
                role = "Warrior"
                special = (f"Armor: {champion.shield_bonus}")

            case Mage():
                role = "Mage"
                special = (f"AP: {champion.ability_power}")

        data.append(
            [
                champion.champion_id,
                champion.name,
                role,
                champion.base_hp,
                champion.base_atk,
                special,
                round(champion.get_combat_power(),2)
            ]
        )

    headers = ["Mã","Tên tướng","Hệ","HP","ATK","Chỉ số riêng","Chiến lực"]

    print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(tabulate(data,headers=headers,tablefmt="fancy_grid"))

def add_champion(pool):
    champion_type = input("Chọn hệ (1-Warrior | 2-Mage): ")
    champion_id = input("Nhập mã tướng: ").strip()

    if find_champion(pool,champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = input_int("Nhập HP: ")
    atk = input_int("Nhập ATK: ")

    if champion_type == "1":
        armor = input_int("Nhập Armor: ")

        champion = Warrior(champion_id,name,hp,atk,armor)

    elif champion_type == "2":
        ap = input_float("Nhập Ability Power: ")
        champion = Mage(champion_id,name,hp,atk,ap)

    else :
        print("Hệ không hợp lệ!")
        return

    pool.append(champion)

    print(
        f"\nThêm tướng thành công!\n"
        f"Mã: {champion.champion_id}\n"
        f"Tên: {champion.name}\n"
        f"Chiến lực: "
        f"{champion.get_combat_power():.0f}"
    )

def compare_champions(pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    c1 = find_champion(pool, id1)
    c2 = find_champion(pool, id2)

    if c1 is None:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if c2 is None:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"\n{c1.champion_id} - "
        f"{c1.name} | "
        f"Chiến lực: "
        f"{c1.get_combat_power():.0f}"
    )

    print(
        f"{c2.champion_id} - "
        f"{c2.name} | "
        f"Chiến lực: "
        f"{c2.get_combat_power():.0f}"
    )

    if c1 > c2:
        print(f"\nKết quả: {c1.name} mạnh hơn {c2.name}")
    elif c2 > c1:
        print(f"\nKết quả: {c2.name} mạnh hơn {c1.name}")
    else:
        print("\nHai tướng ngang sức.")

def calculate_team_power(pool):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input("Nhập danh sách mã tướng: ")

    ids = [champion_id.strip() for champion_id in ids.split(",")]

    total_power = 0

    print("\nDanh sách đội hình:")

    index = 1

    for champion_id in ids:
        champion = find_champion(pool,champion_id)

        if champion is None:
            print(f"Mã tướng {champion_id} không hợp lệ, bỏ qua!")
            continue

        print(
            f"{index}. "
            f"{champion.champion_id} - "
            f"{champion.name} | "
            f"Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

        total_power += champion
        index += 1

    print(f"\nTổng chiến lực đội hình: {total_power:.0f}")


champion_pool = [
    Warrior("WAR01","Rikkei Knight",1200,300,150),
    Warrior("WAR02","Steel Guardian",1500,250,200),
    Mage("MAG01","Rikkei Wizard",800,500,2.0)
]

while True:
    print("""
===== RIKKEI RPG =====
1. Hiển thị bể tướng")
2. Thêm quân cờ")
3. So sánh quân cờ")
4. Tính chiến lực đội hình")
5. Thoát"""
)

    choice = input("Chọn chức năng: "  )

    match choice:
        case "1":
            show_champions(champion_pool)

        case "2":
            add_champion(champion_pool)

        case "3":
            compare_champions(champion_pool)

        case "4":
            calculate_team_power(champion_pool)

        case "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")

