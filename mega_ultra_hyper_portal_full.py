import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import random
import datetime
import string
import math
import time

st.set_page_config(page_title="Mega Ultra Hyper Portal 6.0", layout="wide")
st.title("Mega Ultra Hyper Portal 6.0")
st.write("Най-гигантската интерактивна платформа с над 20+ секции!")

# ---------------------------
# Меню
# ---------------------------
menu = [
    "Начало", "Калкулатори", "Таблици", "Графики", "Игри", "Генератори",
    "Дата и час", "Цитати", "Прогноза", "Финанси", "Бележник", "Списък задачи",
    "Конвертор валута", "Конвертор единици", "Таймери", "Рандом истории",
    "Текстови инструменти", "Генератор таблици", "Интерактивна карта", "Мини викторини", "Мини чатбот"
]
choice = st.sidebar.selectbox("Меню", menu)

# ---------------------------
# Общи функции
# ---------------------------
def поздрави(name):
    st.success(f"Здравей, {name}! Добре дошъл в Mega Ultra Portal 6.0")

def calc_percent(value, percent):
    return value * percent / 100

def bmi_calc(weight, height):
    return round(weight / (height/100)**2,2) if height>0 else 0

def age_calc(birth_year):
    return datetime.datetime.now().year - birth_year

def unit_converter(value, from_unit, to_unit):
    factors = {("кг","гр"):1000,("гр","кг"):0.001,("м","см"):100,("см","м"):0.01,("км","м"):1000,("м","км"):0.001,
               ("литър","мл"):1000,("мл","литър"):0.001,("°C","°F"): lambda c: c*9/5+32,("°F","°C"): lambda f: (f-32)*5/9}
    conv = factors.get((from_unit,to_unit),1)
    return conv(value) if callable(conv) else value*conv

def random_password(length=12):
    chars=string.ascii_letters+string.digits+string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def random_story():
    subjects=["Митко","Иван","Мария","Георги","Светлана"]
    actions=["намира","загубва","спасява","открива","попада"]
    objects=["съкровище","тайна","ключ","карта","книга"]
    places=["в гората","в училище","на плажа","в града","в планината"]
    return f"{random.choice(subjects)} {random.choice(actions)} {random.choice(objects)} {random.choice(places)}."

def count_words(text):
    return len(text.split())

def reverse_text(text):
    return text[::-1]

def simple_chatbot(user_input):
    responses={"здравей":"Здравей! Как си?","как си":"Добре съм, ти как си?","какво правиш":"Генерирам забавни неща!"}
    return responses.get(user_input.lower(),"Интересно, разкажи ми повече...")

# ---------------------------
# Начало
# ---------------------------
if choice=="Начало":
    st.header("Добре дошъл!")
    name = st.text_input("Как се казваш?")
    if name and st.button("Поздрави ме"):
        поздрави(name)
    st.write("Използвай менюто вляво за да разгледаш всички 20+ секции!")

# ---------------------------
# Калкулатори
# ---------------------------
elif choice=="Калкулатори":
    st.header("Калкулатори")
    st.write("Избери калкулатор и въведи стойности, след което натисни 'Изчисли'.")
    calc_choice = st.selectbox("Избери калкулатор", [
        "Обикновен","Процент","BMI","Възраст","Конвертор единици",
        "Тригонометрични функции","Процентно увеличение","Площ/Обем"
    ])
    if calc_choice=="Обикновен":
        a=st.number_input("Първо число"); b=st.number_input("Второ число")
        op=st.selectbox("Операция",["Събиране","Изваждане","Умножение","Деление","Степен"])
        if st.button("Изчисли"):
            if op=="Събиране": r=a+b
            elif op=="Изваждане": r=a-b
            elif op=="Умножение": r=a*b
            elif op=="Деление": r=a/b if b!=0 else "Грешка!"
            elif op=="Степен": r=a**b
            st.info(f"Резултат: {r}")
    elif calc_choice=="Процент":
        val=st.number_input("Стойност"); perc=st.number_input("Процент")
        if st.button("Изчисли процент"): st.info(f"{perc}% от {val} е {calc_percent(val,perc)}")
    elif calc_choice=="BMI":
        w=st.number_input("Тегло (кг)"); h=st.number_input("Височина (см)")
        if st.button("Изчисли BMI"): st.info(f"Вашият BMI е {bmi_calc(w,h)}")
    elif calc_choice=="Възраст":
        year=st.number_input("Година на раждане",1900,datetime.datetime.now().year)
        if st.button("Изчисли възраст"): st.info(f"Възрастта ти е {age_calc(year)}")
    elif calc_choice=="Конвертор единици":
        val=st.number_input("Стойност"); from_unit=st.selectbox("От", ["кг","гр","м","см","км","литър","мл","°C","°F"]); to_unit=st.selectbox("В", ["кг","гр","м","см","км","литър","мл","°C","°F"])
        if st.button("Конвертирай"): st.info(f"{val} {from_unit} = {unit_converter(val,from_unit,to_unit)} {to_unit}")
    elif calc_choice=="Тригонометрични функции":
        angle=st.number_input("Ъгъл (градуси)"); func=st.selectbox("Функция",["sin","cos","tan"])
        if st.button("Изчисли"): rad=math.radians(angle); st.info({"sin":math.sin(rad),"cos":math.cos(rad),"tan":math.tan(rad)}[func])
    elif calc_choice=="Процентно увеличение":
        val=st.number_input("Стойност"); perc=st.number_input("Процент")
        if st.button("Изчисли"): st.info(f"Новата стойност е {val + calc_percent(val,perc)}")
    elif calc_choice=="Площ/Обем":
        shape=st.selectbox("Форма",["Квадрат","Правоъгълник","Кръг","Куб","Конус"])
        if shape=="Квадрат": a=st.number_input("Страна"); st.info(f"Площ: {a*a}")
        elif shape=="Правоъгълник": l=st.number_input("Дължина"); w=st.number_input("Ширина"); st.info(f"Площ: {l*w}")
        elif shape=="Кръг": r=st.number_input("Радиус"); st.info(f"Площ: {math.pi*r**2:.2f}")
        elif shape=="Куб": a=st.number_input("Страна"); st.info(f"Обем: {a**3}")
        elif shape=="Конус": r=st.number_input("Радиус"); h=st.number_input("Височина"); st.info(f"Обем: {math.pi*r**2*h/3:.2f}")

# ---------------------------
# Таймери
# ---------------------------
elif choice=="Таймери":
    st.header("Таймер")
    seconds = st.number_input("Въведи време в секунди", min_value=1, max_value=3600, value=10)
    if st.button("Стартирай таймер"):
        for i in range(seconds,0,-1):
            st.write(f"Оставащо време: {i} сек")
            time.sleep(1)
        st.success("Времето изтече!")

# ---------------------------
# Таблици
# ---------------------------
elif choice=="Таблици":
    st.header("Таблици")
    st.write("Примерна таблица със студенти и резултати:")
    data={"Име":["Митко","Иван","Мария","Светлана","Петър","Елена","Георги","Никола","Анна","Симеон"],
          "Възраст":[14,15,14,16,15,14,17,16,15,14],
          "Клас":[8,9,8,10,9,8,11,10,9,8],
          "Резултат":[random.randint(60,100) for _ in range(10)]}
    df=pd.DataFrame(data)
    st.dataframe(df)
    if st.button("Покажи първите 5 реда"): st.write(df.head(5))
    if st.button("Сортирай по резултат"): st.write(df.sort_values("Резултат",ascending=False))

# ---------------------------
# Графики
# ---------------------------
elif choice=="Графики":
    st.header("Графики")
    st.write("Генерирай графики с произволни стойности:")
    chart_type=st.selectbox("Тип графика", ["Стълбова","Линейна","Кръгова"])
    items=["Ябълки","Банани","Портокали","Круши"]
    values=[random.randint(5,25) for _ in items]
    fig,ax=plt.subplots()
    if chart_type=="Стълбова": ax.bar(items,values,color='skyblue')
    elif chart_type=="Линейна": ax.plot(items,values,marker='o',color='green')
    elif chart_type=="Кръгова": ax.pie(values,labels=items,autopct='%1.1f%%')
    st.pyplot(fig)

# ---------------------------
# Игри
# ---------------------------
elif choice=="Игри":
    st.header("Игри")
    st.write("Отгатни число от 1 до 50")
    secret=random.randint(1,50)
    guess=st.number_input("Твоето число",1,50,1)
    if st.button("Провери число"):
        if guess==secret: st.success("Поздравления! Точно число!"); st.balloons()
        else: st.warning(f"Грешно! Числото беше {secret}")

# ---------------------------
# Генератори
# ---------------------------
elif choice=="Генератори":
    st.header("Генератори")
    gen_choice = st.selectbox("Избери генератор",["Парола","Число","История"])
    if gen_choice=="Парола":
        length=st.number_input("Дължина на паролата",4,32,12)
        if st.button("Генерирай парола"): st.info(random_password(length))
    elif gen_choice=="Число":
        min_val=st.number_input("Минимум",0,10000,1)
        max_val=st.number_input("Максимум",0,10000,100)
        if st.button("Генерирай число"): st.info(random.randint(min_val,max_val))
    elif gen_choice=="История":
        if st.button("Генерирай история"): st.info(random_story())

# ---------------------------
# Дата и час
# ---------------------------
elif choice=="Дата и час":
    st.header("Дата и час")
    now=datetime.datetime.now()
    st.info(f"Сега е: {now.strftime('%d.%m.%Y %H:%M:%S')}")

# ---------------------------
# Цитати
# ---------------------------
elif choice=="Цитати":
    st.header("Цитати")
    quotes=["Животът е кратък, усмихвай се!","Успехът идва с труд и постоянство.","Не се отказвай никога."]
    if st.button("Покажи цитат"): st.info(random.choice(quotes))

# ---------------------------
# Финанси
# ---------------------------
elif choice=="Финанси":
    st.header("Финанси")
    income=st.number_input("Доходи",0,100000,1000)
    expense=st.number_input("Разходи",0,100000,500)
    if st.button("Покажи баланс"):
        balance=income-expense
        st.info(f"Баланс: {balance}")
        fig,ax=plt.subplots()
        ax.bar(["Доходи","Разходи"],[income,expense],color=['green','red'])
        st.pyplot(fig)

# ---------------------------
# Бележник
# ---------------------------
elif choice=="Бележник":
    st.header("Бележник")
    note=st.text_area("Напиши бележка")
    if st.button("Запази бележка"): st.success("Бележката е запазена!")

# ---------------------------
# Списък задачи
# ---------------------------
elif choice=="Списък задачи":
    st.header("Списък задачи")
    task=st.text_input("Добави задача")
    if st.button("Добави"): st.success(f"Задачата '{task}' е добавена!")

# ---------------------------
# Рандом истории
# ---------------------------
elif choice=="Рандом истории":
    st.header("Рандом истории")
    if st.button("Генерирай история"): st.info(random_story())

# ---------------------------
# Текстови инструменти
# ---------------------------
elif choice=="Текстови инструменти":
    st.header("Текстови инструменти")
    text = st.text_area("Въведи текст")
    if st.button("Брой думи"):
        st.info(f"Брой думи: {count_words(text)}")
    if st.button("Обръщане на текста"):
        st.info(f"Обрънат текст: {reverse_text(text)}")

# ---------------------------
# Генератор таблици
# ---------------------------
elif choice=="Генератор таблици":
    st.header("Генератор таблици")
    rows = st.number_input("Редове",1,20,5)
    cols = st.number_input("Колони",1,10,3)
    if st.button("Генерирай таблица"):
        data=[[random.randint(0,100) for _ in range(cols)] for _ in range(rows)]
        st.dataframe(pd.DataFrame(data))

# ---------------------------
# Интерактивна карта (симулирана)
# ---------------------------
elif choice=="Интерактивна карта":
    st.header("Интерактивна карта")
    st.map(pd.DataFrame({
        'lat':[42.6977, 43.2141, 43.2195],
        'lon':[23.3219, 27.9147, 27.8954]
    }))

# ---------------------------
# Мини викторини
# ---------------------------
elif choice=="Мини викторини":
    st.header("Мини викторини")
    question="Коя е столицата на България?"
    answer=st.text_input(question)
    if st.button("Провери отговор"):
        if answer.lower()=="софия": st.success("Правилно!"); st.balloons()
        else: st.error("Грешно! Отговорът е София.")

# ---------------------------
# Мини чатбот
# ---------------------------
elif choice=="Мини чатбот":
    st.header("Мини чатбот")
    user_input=st.text_input("Напиши нещо")
    if st.button("Отговори"): st.info(simple_chatbot(user_input))
