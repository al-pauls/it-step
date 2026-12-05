import subprocess
from datetime import datetime


def run_git(command):
    result = subprocess.run(command, shell=True, text=True)
    if result.returncode != 0:
        print(f"Ошибка при выполнении: {command}")
        return False
    return True


def main():
    # Спрашиваем описание (можно просто нажать Enter)
    msg = input(
        "Что сделали на уроке? (нажмите Enter для авто-названия): "
    ).strip()

    if not msg:
        now = datetime.now().strftime("%d.%m.%Y %H:%M")
        msg = f"Урок от {now}"

    print("\n1. Добавляю файлы...")
    if not run_git("git add ."):
        return

    print("2. Сохраняю изменения (commit)...")
    # Если изменений нет, git commit вернет код ошибки, это нормально
    subprocess.run(f'git commit -m "{msg}"', shell=True)

    print("3. Отправляю на GitHub (push)...")
    if run_git("git push"):
        print("\n✅ Готово! Все успешно сохранено на GitHub.")


if __name__ == "__main__":
    main()
    input("\nНажмите Enter, чтобы закрыть...")
