import random


def show_status(player, monster):
    print(f"\n{player['name']} HP: {player['hp']}/{player['max_hp']} | 물약: {player['potions']}개")
    print(f"{monster['name']} HP: {monster['hp']}/{monster['max_hp']}")


def battle():
    print("=== 작은 용사와 슬라임 ===")
    name = input("용사의 이름을 입력하세요: ").strip() or "용사"
    player = {"name": name, "hp": 40, "max_hp": 40, "attack": 9, "potions": 3}
    monster = {"name": "슬라임", "hp": 30, "max_hp": 30, "attack": 6}

    print(f"\n{player['name']} 앞에 야생 슬라임이 나타났다!")

    while player["hp"] > 0 and monster["hp"] > 0:
        show_status(player, monster)
        print("\n무엇을 할까요?")
        print("1. 공격하기")
        print("2. 물약 마시기")
        print("3. 도망가기")
        choice = input("> ").strip()

        if choice == "1":
            damage = random.randint(player["attack"] - 2, player["attack"] + 3)
            monster["hp"] = max(0, monster["hp"] - damage)
            print(f"\n{player['name']}의 공격! 슬라임에게 {damage}의 피해를 줬다.")
            if monster["hp"] <= 0:
                break
        elif choice == "2":
            if player["potions"] <= 0:
                print("물약이 없다!")
                continue
            if player["hp"] == player["max_hp"]:
                print("이미 체력이 가득 차 있다.")
                continue
            player["potions"] -= 1
            heal = min(15, player["max_hp"] - player["hp"])
            player["hp"] += heal
            print(f"\n물약을 마셔 체력을 {heal} 회복했다.")
        elif choice == "3":
            print("\n용사는 무사히 도망쳤다. 다음 모험에서 만나요!")
            return
        else:
            print("1, 2, 3 중에서 골라주세요.")
            continue

        damage = random.randint(monster["attack"] - 2, monster["attack"] + 2)
        player["hp"] = max(0, player["hp"] - damage)
        print(f"슬라임의 반격! {player['name']}이(가) {damage}의 피해를 입었다.")

    if player["hp"] > 0:
        print(f"\n승리! {player['name']}이(가) 슬라임을 물리쳤다!")
        print("경험치 10과 골드 5를 얻었다.")
    else:
        print(f"\n패배... {player['name']}은(는) 쓰러졌다.")


if __name__ == "__main__":
    battle()
