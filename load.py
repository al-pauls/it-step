import subprocess


def main():
    print("Скачиваю последние изменения с GitHub...\n")

    # --rebase помогает избежать лишних коммитов слияния
    result = subprocess.run("git pull", shell=True)

    if result.returncode == 0:
        print("\n✅ Готово! Все домашние файлы загружены, можно работать.")
    else:
        print("\n⚠️ Возникла ошибка при загрузке.")
        print(
            "Возможно, на школьном ПК остались несохраненные изменения, которые"
            " конфликтуют с домашними."
        )


if __name__ == "__main__":
    main()
    input("\nНажмите Enter, чтобы закрыть...")
