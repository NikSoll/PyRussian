import re
import sys
from io import StringIO
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class Русский_язык:
	def __init__(self):
		self.перевод={
		"Если":"if",
		"Иначе":"else",
		"ИначеЕсли":"elif",
		"Пока":"while",
		"Для":"for",
		"В":"in",
		"Диапазон":"range",
		"Функция":"def",
		"Класс":"class",
		"Вернуть":"return",
		"Импорт":"import",
		"Из":"from",
		"Как":"as",
		"ВсеПравильно":"try",
		"ЕслиОшибка":"except",
		"ВернутьОшибку":"raise",

		"Истина":"True",
		"Ложь":"False",
		"Нет":"None",

		"Вывод":"print",
		"Ввод":"input",
		"Длина":"len",
		"Тип":"type",
		"Строка":"str",
		"Число":"int",
		"Дробь":"float",
		"Список":"list",
		"Словарь":"dict"
		}
		self.операторы={
		"И":"and",
		"ИЛИ": "or",
		"НЕ":"not"
		}

	def _перевод_кода(self, код):
		for русск, англ in self.операторы.items():
			код=re.sub(r'\b'+русск+r'\b',англ, код)

		for русск, англ in self.перевод.items():
			код=re.sub(r'\b'+русск+r'\b',англ, код)
		return код

	def выполнить(self, код, вывод_виджет=None): 
		русский_код = self._перевод_кода(код)

		old_stdout=sys.stdout
		if вывод_виджет:
			sys.stdout=StringIO()

		try:
			exec(русский_код, globals())
			результат=""

			if вывод_виджет:
				результат = sys.stdout.getvalue()
				вывод_виджет.insert(tk.END, результат)
				вывод_виджет.see(tk.END)
			return True, результат

		except Exception as e:
			ошибка = f"Ошибка: {e}"

			if вывод_виджет:
				вывод_виджет.insert(tk.END, ошибка + "\n", "error")
				вывод_виджет.see(tk.END)
			return False, ошибка

		finally:
			sys.stdout=old_stdout

class Окно:
	def __init__(self, root):
		self.root=root
		self.root.title("Интерпретатор Питона на Русском для детей")
		self.root.geometry("1200x900")
		self.root.configure(bg="#FFFFFF")

		self.язык=Русский_язык()

		self.примеры = {
            "Привет мир": '''Вывод("Привет, мир!")\nВывод(2 + 3)''',
            
            "Условия": '''возраст = 20\nЕсли возраст >= 18:\n    Вывод("Совершеннолетний")\nИначе:\n    Вывод("Несовершеннолетний")''',
            
            "Циклы": '''Вывод("Цикл Для:")\nДля i В Диапазон(5):\n    Вывод(f"Число: {i}")\n\nВывод("\\\\nЦикл Пока:")\nсчетчик = 0\nПока счетчик < 3:\n    Вывод(f"Счетчик: {счетчик}")\n    счетчик += 1''',
            
            "Функции": '''Функция сложить(а, б):\n    Вернуть а + б\n\nФункция факториал(n):\n    Если n <= 1:\n        Вернуть 1\n    Иначе:\n        Вернуть n * факториал(n-1)\n\nВывод(f"5 + 3 = {сложить(5, 3)}")\nВывод(f"Факториал 5 = {факториал(5)}")''',
            
            "Операторы": '''а = 10\nб = 5\nЕсли а > 5 И б < 10:\n    Вывод("Оба условия истинны")\n\nЕсли НЕ а == б:\n    Вывод("а не равно б")'''
        }
		self.создать_окно()

	def создать_окно(self):
		main_frame=ttk.Frame(self.root)
		main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

		title_label=ttk.Label(main_frame, text="Интепретатор Питона на Русском для детей", font=("Arial", 16, "bold"))
		title_label.pack(fill=tk.X, pady=(0,10))

		top_frame=ttk.Frame(main_frame)
		top_frame.pack(fill=tk.X, pady=(0,10))

		ttk.Button(top_frame, text="Выполнить (F5)", command=self.выполнить_код).pack(side=tk.LEFT, padx=(0,5))
		ttk.Button(top_frame, text="Очистить", command=self.очистить).pack(side=tk.LEFT, padx=5)
		ttk.Button(top_frame, text="Примеры", command=self.показать_примеры).pack(side=tk.LEFT, padx=5)

		self.пример_combobox=ttk.Combobox(top_frame, values=list(self.примеры.keys()), state="readonly", width=15)
		self.пример_combobox.pack(side=tk.LEFT, padx=5)
		self.пример_combobox.bind("<<ComboboxSelected>>", self.загрузить_пример)

		code_frame=ttk.LabelFrame(main_frame, text="Введите код на Питоне")
		code_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

		self.ввод_кода=scrolledtext.ScrolledText(code_frame, wrap=tk.WORD, width=80, height=15, font=("Consolas",11),bg="#9370DB",fg="white", insertbackground="white")
		self.ввод_кода.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

		output_frame=ttk.LabelFrame(main_frame, text="Результат кода")
		output_frame.pack(fill=tk.BOTH, expand=True)

		self.вывод_кода=scrolledtext.ScrolledText(output_frame, wrap=tk.WORD, width=80, height=15, font=("Consolas",11),bg="#9370DB",fg="white")
		self.вывод_кода.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
		self.вывод_кода.tag_configure("error",foreground="red")

		self.status_bar=ttk.Label(main_frame, text="Готов к работе", relief=tk.SUNKEN)
		self.status_bar.pack(fill=tk.X, pady=(5,0))

		self.root.bind('<F5>', lambda e:self.выполнить_код())
		self.ввод_кода.bind('<Control-Return>', lambda e: self.выполнить_код())

	def выполнить_код(self):
		код = self.ввод_кода.get("1.0", tk.END).strip()
		if not код:
			messagebox.showwarning("Ошибка", "Введите код")
			return

		self.вывод_кода.delete("1.0", tk.END)
		self.вывод_кода.insert(tk.END,"Выполняется...\n"+"="*50+"\n")
		self.status_bar.config(text="Выполнение кода...")

		успех, результат= self.язык.выполнить(код, self.вывод_кода)

		if успех:
			self.вывод_кода.insert(tk.END,"\n"+"="*50+"\nВыполнение завершено успешно")
			self.status_bar.config(text="Выполнение завершено успешно")
		else:
			self.status_bar.config(text="Обнаружены ошибки")

	def очистить(self):
		self.ввод_кода.delete("1.0", tk.END)
		self.вывод_кода.delete("1.0", tk.END)
		self.status_bar.config(text="Очищено")

	def показать_примеры(self):
		примеры_текст="Доступные примеры: \n\n"
		for название, код in self.примеры.items():
			примеры_текст+=f"* {название}\n"

		messagebox.showinfo("Примеры кода", примеры_текст)

	def загрузить_пример(self, event):
		выбранный=self.пример_combobox.get()
		if выбранный in self.примеры:
			self.очистить()
			self.ввод_кода.insert("1.0",self.примеры[выбранный])
			self.status_bar.config(text=f"Загружен пример: {выбранный}")

def main():
	root=tk.Tk()
	app=Окно(root)
	начальный_код = '''# Добро пожаловать в русский Питон!
Вывод("Привет, мир!")

а = 10
б = 5
Вывод(f"{а} + {б} = {а + б}")

Если а > б И а > 0:
	Вывод("а больше б и положительное")
Иначе:
	Вывод("Условие не выполнено")

Для i В Диапазон(3):
	Вывод(f"Итерация: {i}")
'''
	app.ввод_кода.insert("1.0", начальный_код)
	root.mainloop()

if __name__ == "__main__":
	main()