import test_cases

def alice_function(n:int, nums: list[int]) -> None:
    nums.sort()
    nums = nums[::-1]
    pile_1 = []
    pile_2 = []
    for i in range(n):
        if sum_array(pile_1) < sum_array(pile_2):
            pile_1.append(nums[i])
        else:
            pile_2.append(nums[i])
    return [pile_1, pile_2]
    

def sum_array(arr: list[int]) -> int:
    total = 0
    for num in arr:
        total += num
    return total

def print_piles(piles: list[list[int]]) -> None:
    print("Pile 1 contents: ", end="")
    print_array(piles[0])
    print("pile1 total: ", sum_array(piles[0]), "\n")
    print("Pile 2 contents: ", end="")
    print_array(piles[1])
    print("pile2 total: ", sum_array(piles[1]), "\n")
    print("Difference between Pile1 and Pile2: ", abs(sum_array(piles[0]) - sum_array(piles[1])))

def print_array(arr: list[int]) -> None:
    for num in arr:
        print(num, end=" ")
    print()

def main():
    for case in test_cases.test_cases:
        arr = case
        greedy_piles = alice_function(len(arr), arr)
        print_piles(greedy_piles)
        print("--------------------------------------------------")


if __name__ == "__main__":
    main()