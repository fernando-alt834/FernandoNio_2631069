# soal 1 - nilai mahasiswa

# npm, nama, tugas, uts, uas, hadir
students = [
    ["2531001", "Andi", 80, 75, 88, 14],
    ["2531002", "Siti", 90, 85, 92, 13],
    ["2531003", "Budi", 70, 60, 55, 12],
    ["2531004", "Rina", 85, 78, 80, 9],
    ["2531005", "Dewi", 60, 50, 40, 14],
    ["2531006", "Yoga", 75, 82, 70, 11],
]
grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = [0] * len(grade_names)

PASSING_GRADES = ["A", "A-", "B+", "B", "B-", "C+", "C"]
MIN_ATTENDANCE = 11  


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


def input_new_npm():
    while True:
        npm = input("NPM (7 digit): ").strip()
        if len(npm) != 7 or not npm.isdigit():
            print("  NPM harus 7 digit angka.")
        elif find_student_index(npm) != -1:
            print("  NPM sudah terdaftar.")
        else:
            return npm


def input_name():
    while True:
        name = input("Nama: ").strip()
        if name == "":
            print("  Nama tidak boleh kosong.")
        else:
            return name


def calculate_final_score(student):
    return round(0.2 * student[2] + 0.3 * student[3] + 0.5 * student[4], 2)


def get_grade(student):
    if student[5] < MIN_ATTENDANCE:
        return "E", "E (kehadiran)"
    score = calculate_final_score(student)
    for i in range(len(grade_limits)):
        if score >= grade_limits[i]:
            return grade_names[i], grade_names[i]
    return "E", "E"


def is_passed(grade):
    return grade in PASSING_GRADES


def find_student_index(npm):
    for i in range(len(students)):
        if students[i][0] == npm:
            return i
    return -1


def print_header():
    print(f"{'NPM':<9}{'Nama':<10}{'Tugas':>6}{'UTS':>5}{'UAS':>5}{'Hadir':>6}"
          f"{'NA':>8}  {'Huruf':<15}{'Ket'}")
    print("-" * 78)


def print_student_row(student):
    grade, grade_label = get_grade(student)
    status = "LULUS" if is_passed(grade) else "TIDAK LULUS"
    print(f"{student[0]:<9}{student[1]:<10}{student[2]:>6}{student[3]:>5}{student[4]:>5}"
          f"{student[5]:>6}{calculate_final_score(student):>8.2f}  {grade_label:<15}{status}")


def show_students():
    if len(students) == 0:
        print("Data mahasiswa masih kosong.")
        return
    print_header()
    for student in students:
        print_student_row(student)


def add_student():
    print("\n--- TAMBAH MAHASISWA ---")
    npm = input_new_npm()
    name = input_name()
    assignment = input_number("Nilai tugas (0-100): ", 0, 100)
    midterm = input_number("Nilai UTS (0-100): ", 0, 100)
    final_exam = input_number("Nilai UAS (0-100): ", 0, 100)
    attendance = input_number("Kehadiran (0-14): ", 0, 14)
    students.append([npm, name, assignment, midterm, final_exam, attendance])
    print("Mahasiswa berhasil ditambahkan:")
    print_header()
    print_student_row(students[-1])


def update_student():
    print("\n--- UBAH NILAI ---")
    npm = input("NPM mahasiswa: ").strip()
    index = find_student_index(npm)
    if index == -1:
        print("Mahasiswa tidak ditemukan.")
        return
    student = students[index]
    print("Komponen: 1 Tugas  2 UTS  3 UAS  4 Hadir")
    choice = input_number("Pilih komponen: ", 1, 4)
    if choice == 4:
        student[5] = input_number("Kehadiran baru (0-14): ", 0, 14)
    else:
        labels = ["", "tugas", "UTS", "UAS"]
        student[choice + 1] = input_number(f"Nilai {labels[choice]} baru (0-100): ", 0, 100)
    print("Nilai berhasil diubah:")
    print_header()
    print_student_row(student)


def search_students():
    print("\n--- CARI MAHASISWA ---")
    keyword = input("Kata kunci (NPM / nama): ").strip().lower()
    if keyword == "":
        print("Kata kunci tidak boleh kosong.")
        return
    found = []
    for student in students:
        if keyword not in student[0] and keyword not in student[1].lower():
            continue
        found.append(student)
    if len(found) == 0:
        print("Tidak ada mahasiswa yang cocok.")
        return
    print_header()
    for student in found:
        print_student_row(student)


def count_grades():
    for i in range(len(grade_count)):
        grade_count[i] = 0
    for student in students:
        grade, _ = get_grade(student)
        grade_count[grade_names.index(grade)] += 1


def show_statistics():
    print("\n--- STATISTIK KELAS ---")
    if len(students) == 0:
        print("Data mahasiswa masih kosong, statistik belum bisa ditampilkan.")
        return
    total = 0
    highest = students[0]
    lowest = students[0]
    passed = 0
    for student in students:
        score = calculate_final_score(student)
        total += score
        if score > calculate_final_score(highest):
            highest = student
        if score < calculate_final_score(lowest):
            lowest = student
        grade, _ = get_grade(student)
        if is_passed(grade):
            passed += 1
    count_grades()
    distribution = ""
    for i in range(len(grade_names)):
        if grade_count[i] > 0:
            distribution += f"{grade_names[i]}={grade_count[i]}  "
    print(f"Jumlah mahasiswa : {len(students)}")
    print(f"Rata-rata kelas  : {total / len(students):.2f}")
    print(f"Tertinggi        : {highest[1]} ({calculate_final_score(highest):.2f})")
    print(f"Terendah         : {lowest[1]} ({calculate_final_score(lowest):.2f})")
    print(f"Lulus            : {passed}")
    print(f"Tidak lulus      : {len(students) - passed}")
    print(f"Distribusi       : {distribution.strip()}")


def show_top_three():
    print("\nPERINGKAT 3 BESAR")
    used = []
    for rank in range(1, 4):
        best_index = -1
        for i in range(len(students)):
            if i in used or students[i][5] < MIN_ATTENDANCE:
                continue
            if best_index == -1 or calculate_final_score(students[i]) > calculate_final_score(students[best_index]):
                best_index = i
        if best_index == -1:
            break
        used.append(best_index)
        student = students[best_index]
        print(f"{rank}. {student[1]:<10}{calculate_final_score(student):.2f}")
    if len(used) == 0:
        print("Belum ada mahasiswa yang bisa diperingkat.")


def show_menu():
    print("\n===== SISTEM PENGOLAHAN NILAI MAHASISWA =====")
    print("1 Lihat daftar nilai")
    print("2 Tambah mahasiswa")
    print("3 Ubah nilai mahasiswa")
    print("4 Cari mahasiswa")
    print("5 Statistik kelas")
    print("6 Peringkat 3 besar")
    print("0 Keluar")


def main():
    while True:
        show_menu()
        choice = input_number("Pilih menu: ", 0, 6)
        if choice == 0:
            print("Terima kasih!")
            break
        elif choice == 1:
            show_students()
        elif choice == 2:
            add_student()
        elif choice == 3:
            update_student()
        elif choice == 4:
            search_students()
        elif choice == 5:
            show_statistics()
        else:
            show_top_three()


main()
