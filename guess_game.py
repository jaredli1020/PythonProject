import random

def start_game():
    print("--- 欢迎来到猜数字游戏！ ---")
    # 随机生成一个 1 到 100 之间的数字
    secret_number = random.randint(1, 100)
    attempts = 0
    
    while True:
        try:
            guess = int(input("请输入你猜的数字 (1-100): "))
            attempts += 1
            
            if guess < secret_number:
                print("太小了，再试一次！")
            elif guess > secret_number:
                print("太大了，再试一次！")
            else:
                print(f"恭喜你！你用了 {attempts} 次猜中了数字 {secret_number}！")
                break
        except ValueError:
            print("请输入有效的数字哦！")

if __name__ == "__main__":
    start_game()