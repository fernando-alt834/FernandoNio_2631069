# soal 6 - kuis pilihan ganda

questions = [
    ["Python", "Mudah", "Fungsi untuk menampilkan output?", ["input()", "print()", "show()", "echo()"], "B"],
    ["Python", "Mudah", "Tipe data bilangan desimal?", ["int", "str", "float", "bool"], "C"],
    ["Python", "Sedang", "Hasil dari 7 // 2?", ["3.5", "3", "4", "1"], "B"],
    ["Python", "Sulit", "Hasil len([1, [2, 3], 4])?", ["4", "2", "3", "error"], "C"],
    ["Umum TI", "Mudah", "Kepanjangan CPU?", ["Central Processing Unit", "Computer Personal Unit",
                                              "Central Program Utility", "Control Processing Unit"], "A"],
    ["Umum TI", "Sedang", "1 byte = berapa bit?", ["4", "8", "16", "1024"], "B"],
    ["Umum TI", "Sedang", "Protokol web yang aman?", ["FTP", "HTTP", "HTTPS", "SMTP"], "C"],
    ["Umum TI", "Sulit", "Bilangan biner dari 13?", ["1101", "1011", "1110", "1001"], "A"],
]
players = []  
wrong_count = [0] * len(questions)

CATEGORIES = ["Python", "Umum TI"]
LEVELS = ["Mudah", "Sedang", "Sulit"]
LEVEL_POINTS = [10, 20, 30]
LETTERS = ["A", "B", "C", "D"]
ADMIN_PIN = "admin123"
MAX_SKIPS = 2
STREAK_TARGET = 3
STREAK_BONUS = 15
HARD_PENALTY = 10


def input_number(prompt, min_value, max_value):
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("  Input harus berupa angka.")
            continue
        value = int(text)
        if value < min_value or value > max_value:
            print(f"  Angka harus antara {min_value} sampai {max_value}.")
            continue
        return value


def input_text(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("  Input tidak boleh kosong.")
        else:
            return text


def input_answer_key():
    while True:
        key = input("Kunci jawaban (A-D): ").strip().upper()
        if key in LETTERS:
            return key
        print("  Kunci harus A, B, C, atau D.")


def get_points(level, is_correct):
    if is_correct:
        return LEVEL_POINTS[LEVELS.index(level)]
    elif level == "Sulit":
        return -HARD_PENALTY
    else:
        return 0


def get_predicate(percentage):
    if percentage >= 85:
        return "Luar Biasa"
    elif percentage >= 70:
        return "Bagus"
    elif percentage >= 50:
        return "Cukup"
    else:
        return "Perlu Belajar Lagi"


def format_percentage(value):
    return f"{value:g}%"


def show_question(number, question, score):
    print(f"\nSoal {number} [{question[0]} - {question[1]}]  Skor sementara: {score}")
    print(question[2])
    for i in range(4):
        print(f"  {LETTERS[i]}. {question[3][i]}")


def ask_answer(skips_used):
    while True:
        answer = input("Jawaban (A/B/C/D, L = lewati): ").strip().upper()
        if answer in LETTERS:
            return answer
        if answer == "L":
            if skips_used < MAX_SKIPS:
                return answer
            print("  Jatah lewati sudah habis (maksimal 2).")
            continue
        print("  Jawaban tidak valid, ulangi soal ini.")


def choose_category():
    print("Kategori: 1 Python  2 Umum TI  3 Semua")
    choice = input_number("Pilih kategori: ", 1, 3)
    if choice == 3:
        return "Semua"
    return CATEGORIES[choice - 1]


def start_quiz():
    print("\n--- MULAI KUIS ---")
    name = input_text("Nama: ")
    category = choose_category()
    score = 0
    correct = 0
    total = 0
    streak = 0
    skips_used = 0
    for i in range(len(questions)):
        question = questions[i]
        if category != "Semua" and question[0] != category:
            continue
        total += 1
        show_question(i + 1, question, score)
        answer = ask_answer(skips_used)
        if answer == "L":
            skips_used += 1
            streak = 0
            print(f"Soal {i + 1} DILEWATI (skor {score})")
            continue
        is_correct = answer == question[4]
        points = get_points(question[1], is_correct)
        score += points
        bonus_text = ""
        if is_correct:
            correct += 1
            streak += 1
            if streak == STREAK_TARGET:
                score += STREAK_BONUS
                streak = 0
                bonus_text = f" +{STREAK_BONUS} bonus beruntun"
            print(f"Soal {i + 1} BENAR +{points}{bonus_text} (skor {score}) | Kunci: {question[4]}")
        else:
            streak = 0
            wrong_count[i] += 1
            print(f"Soal {i + 1} SALAH {points:+d} (skor {score}) | Kunci: {question[4]}")
    if total == 0:
        print("Belum ada soal di kategori ini.")
        return
    percentage = correct / total * 100
    print(f"\nSkor {score} | Benar {correct}/{total} ({format_percentage(percentage)}) | "
          f"{get_predicate(percentage)}")
    players.append([name, category, score, correct, total])


def sort_players_by_score():
    result = players[:]
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j][2] < current[2]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def show_leaderboard():
    print("\nPAPAN PERINGKAT")
    if len(players) == 0:
        print("Belum ada pemain.")
        return
    ranked = sort_players_by_score()
    for i in range(len(ranked)):
        if i == 5:
            break
        p = ranked[i]
        print(f"{i + 1}. {p[0]:<10}{p[1]:<9}{p[2]:>5}  {p[3]}/{p[4]}")


def check_admin_pin():
    for attempt in range(1, 4):
        if input("PIN admin: ").strip() == ADMIN_PIN:
            return True
        print(f"  PIN salah ({attempt}/3).")
    print("Terlalu banyak salah, kembali ke menu utama.")
    return False


def add_question():
    print("\n--- TAMBAH SOAL ---")
    print("Kategori: 1 Python  2 Umum TI")
    category = CATEGORIES[input_number("Pilih kategori: ", 1, 2) - 1]
    print("Level: 1 Mudah  2 Sedang  3 Sulit")
    level = LEVELS[input_number("Pilih level: ", 1, 3) - 1]
    text = input_text("Soal: ")
    options = []
    for letter in LETTERS:
        options.append(input_text(f"Pilihan {letter}: "))
    answer = input_answer_key()
    questions.append([category, level, text, options, answer])
    wrong_count.append(0)
    print(f"Soal nomor {len(questions)} berhasil ditambahkan.")


def show_question_statistics():
    print("\n--- STATISTIK SOAL ---")
    if len(questions) == 0:
        print("Bank soal masih kosong.")
        return
    most_index = 0
    for i in range(len(questions)):
        print(f"Soal {i + 1:<3}{questions[i][2]:<40} salah {wrong_count[i]} kali")
        if wrong_count[i] > wrong_count[most_index]:  # kalau seri ambil yg duluan
            most_index = i
    if wrong_count[most_index] == 0:
        print("\nBelum ada soal yang dijawab salah.")
    else:
        print(f"\nPaling sering salah: Soal {most_index + 1} \"{questions[most_index][2]}\" "
              f"({wrong_count[most_index]} kali)")


def show_menu():
    print("\n===== APLIKASI KUIS PILIHAN GANDA =====")
    print("1 Mulai kuis")
    print("2 Papan peringkat")
    print("3 Tambah soal (admin)")
    print("4 Statistik soal (admin)")
    print("0 Keluar")


def main():
    while True:
        show_menu()
        choice = input_number("Pilih menu: ", 0, 4)
        if choice == 0:
            print("Terima kasih sudah bermain!")
            break
        elif choice == 1:
            start_quiz()
        elif choice == 2:
            show_leaderboard()
        elif choice == 3:
            if check_admin_pin():
                add_question()
        else:
            if check_admin_pin():
                show_question_statistics()


main()
