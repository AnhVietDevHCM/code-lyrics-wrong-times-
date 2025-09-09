import sys
from time import sleep
import random

def printLyrics():
    lines = [
        ("Em quay đi, ta mất nhau", 0.07),
        ("yêu thương kia đành cất sâu", 0.06),
        ("Yeah, con tim anh đã rất đau", 0.04),
        ("đi nơi đâu để có phép nhiệm màu?", 0.05),
        ("Anh không muốn phải níu đâu", 0.05),
        ("hai ta chưa từng hiểu nhau", 0.05),
        ("Cứ chạy đi, tìm nơi mà em thấy em thuộc về", 0.05),
        ("Mặc kệ những tiếc nuối tìm tới khi mưa còn rơi", 0.05),
        ("Cơn đau kia anh nhận lấy riêng anh mà thôi, em đâu cần quay đầu lại?", 0.05),
        ("Và chỉ cần một lần cuối gỡ những nút thắt, quên đi mắt môi", 0.04),
        ("350 xé đôi, cơn đau kia sẽ nguôi", 0.1),
        ("Bởi vì anh cũng sẽ phải quên", 0.048),
        ("liệu không cần em ở bên", 0.048),
        ("Nhìn mưa lao đi trong đêm", 0.048),
        ("rồi lại lay lắt trên bậc thềm", 0.048),
        ("Liệu rằng mưa sẽ cuốn nàng đi", 0.048),
        ("hoặc là vương lên trên đôi mi?", 0.045),
        ("Chỉ là cô đơn anh mỗi khi,", 0.04),
        ("khua tay anh giấu đi", 0.04)
    ]

    delays = [0.1, 0.1, 0.1, 0.4, 0.3, 0.2, 0.4, 0.3, 0.18, 0.1, 0.4, 0.3, 0.3, 0.3, 0.2, 0.2, 0.2, 0.2, 10]

    for i, (line, char_delay) in enumerate(lines):
        for char in line:
            print(char, end="")
            sys.stdout.flush()
            sleep(char_delay)
        print()
        sleep(delays[i])

printLyrics()
       