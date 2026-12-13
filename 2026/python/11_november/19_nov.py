def can_see_stage(num_list: list[list[int]]) -> bool:
    for i in range(len(num_list[0])):
        for j in range(len(num_list) - 1):
            if num_list[j][i] > num_list[j + 1][i]:
                return False
    return True

# print(can_see_stage([
#   [1, 2, 3],
#   [4, 5, 6],
#   [7, 8, 9]
# ]))
# print(can_see_stage([
#   [0, 0, 0],
#   [1, 1, 1],
#   [2, 2, 2]
# ]))
# print(can_see_stage([
#   [2, 0, 0], 
#   [1, 1, 1], 
#   [2, 2, 2]
# ]))

def battle(action_dic: dict[str, int]) -> str:
    hero_health: int = action_dic["pHP"]
    mons_health: int = action_dic["mHP"]

    hero_att: int = (action_dic["pATT"] * 2) - action_dic["mDEF"]
    mons_att: int = (action_dic["mATT"] * 2) - action_dic["pDEF"]

    print("hero_att", hero_att)
    print("mons_att", mons_att)

    total_rounds: int = 0

    while(hero_health > 0 and mons_health > 0):
        hero_health -= mons_att
        mons_health -= hero_att

        print("hero_health", hero_health)
        print("mons_health", mons_health)

        total_rounds += 1
        print("total_rounds", total_rounds)

        if hero_health <= 0 and mons_health > 0:
            return f"Game Over in {total_rounds} rounds"

    return f"Victory in {total_rounds} rounds"

print(battle({
  "pHP": 10,
  "pATT": 10,
  "pDEF": 10,
  "pPOT": 2,
  "mHP": 10,
  "mATT": 8,
  "mDEF": 14
}))
