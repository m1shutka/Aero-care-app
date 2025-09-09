import flet as ft
import os
from flet.security import encrypt, decrypt
from dotenv import load_dotenv
from stages import stages, progress
from math import ceil

stage = 0
current_stages = [['aa1', {'prev': stages['aa1']['prev'], 'next': stages['aa1']['next'], 'attr': {'type':'1'}}]]
current_progress = [{1: False}]
#current_flags = {'flag_changes': False, 'manipulations': False}
autorized = False
current_card = 0

def main(page: ft.Page):

    def print_current_stages():
        print('---   ---   ---')
        for i in range(len(current_stages)):
            print(str(i + 1) + ')' + current_stages[i][0] + '-->>' + str(current_progress[i]))


    #Изменение состояния конпки и сохранение результата в журнале
    def change_btn_state(e):

        #Получаем стили этапа
        controls = e.page.controls[0].content.content.controls
        #Вводим необходимое начение выбранных элементов на данном этапе
        total_trues = None

        #Если нужно выбрать один из нескольких вариантов
        if current_stages[stage][1]['attr']['type'] == '1':
            total_trues = 1

            #Изменяем визуальыне стили
            for i in range(len(controls)):

                if controls[i].data == e.control.data:

                    if str(type(controls[i])) == "<class 'flet.core.filled_button.FilledButton'>":
                        controls[i] = ft.OutlinedButton(content=ft.Text(controls[i].content.value, text_align=ft.TextAlign.CENTER), 
                                                        data=controls[i].data, 
                                                        on_click=change_btn_state, 
                                                        width=300, height=50)
                    else:
                        controls[i] = ft.FilledButton(content=ft.Text(controls[i].content.value, text_align=ft.TextAlign.CENTER), 
                                                        data=controls[i].data, 
                                                        on_click=change_btn_state, 
                                                        width=300, height=50)

                elif controls[i].data != None:
                    controls[i] = ft.OutlinedButton(content=ft.Text(controls[i].content.value, text_align=ft.TextAlign.CENTER), 
                                                    data=controls[i].data, 
                                                    on_click=change_btn_state,
                                                        width=300, height=50)

                
            #Вносим изменеия в журнал
            for i in range(1, len(current_progress[stage]) + 1):

                if i == e.control.data:
                    current_progress[stage][i] = not current_progress[stage][i]
                else:
                    current_progress[stage][i] = False

                if current_progress[stage][i] == True:
                    total_trues -= 1

        #Если нужно выбрать все из нескольких вариантов
        elif current_stages[stage][1]['attr']['type'] == '2':
            total_trues = len(current_progress[stage])

             #Изменяем визуальыне стили
            for i in range(len(controls)):

                if controls[i].data == e.control.data:

                    if str(type(controls[i])) == "<class 'flet.core.filled_button.FilledButton'>":
                        controls[i] = ft.OutlinedButton(content=ft.Text('Выполнить', text_align=ft.TextAlign.CENTER), 
                                                        style=ft.ButtonStyle(color=ft.Colors.GREEN), 
                                                        data=controls[i].data, 
                                                        on_click=change_btn_state, 
                                                        width=300, height=50)
                    else:
                        controls[i] = ft.FilledButton(content=ft.Text('Выполнено', text_align=ft.TextAlign.CENTER), 
                                                      bgcolor=ft.Colors.GREEN, 
                                                      data=controls[i].data, 
                                                      on_click=change_btn_state, 
                                                      width=300, height=50)

            #Вносим изменеия в журнал
            for i in range(1, len(current_progress[stage]) + 1):

                if i == e.control.data:
                    current_progress[stage][i] = not current_progress[stage][i]

                if current_progress[stage][i] == True:
                    total_trues -= 1

        #Вкл/выкл кнопки перехода на новый этап
        if total_trues <= 0:

            if stage == 1:
                controls[len(controls) - 1] = ft.FilledButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                              on_click=next_stage, 
                                                              bgcolor=ft.Colors.GREEN, 
                                                              width=300, height=50)
            else:
                controls[len(controls) - 1].controls[len(controls[len(controls) - 1].controls) - 1] = ft.FilledButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                                                                      on_click=next_stage, 
                                                                                                                      bgcolor=ft.Colors.GREEN, 
                                                                                                                      width=100, height=50)
        else: 
            
            if stage == 1:
                controls[len(controls) - 1] = ft.OutlinedButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                disabled=True, 
                                                                width=300, height=50)
            else:
                controls[len(controls) - 1].controls[len(controls[len(controls) - 1].controls) - 1] = ft.OutlinedButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                                                                        disabled=True, 
                                                                                                                        width=100, height=50)

        page.update()


    #Переход на новый этап, обработчик нажатия на конпку "Далее"
    def next_stage(e):

        global stage, current_stages, current_progress

        if stage == 0:
            current_stages.append([current_stages[stage][1]['next'], stages[current_stages[stage][1]['next']].copy()])
            current_progress.append(progress[current_stages[stage][1]['next'][2:]].copy())
        else:
            #Ищем выбранный пункт

            if current_stages[stage][1]['attr']['type'] == '2':
                true_key = 1
            elif current_stages[stage][0][2:] == '17.1':
                true_key = 1
            else:
                for key in current_progress[stage].keys():
                    if current_progress[stage][key]:
                        true_key = key

            current_stages.append([current_stages[stage][1]['next'][true_key], stages[current_stages[stage][1]['next'][true_key]].copy()])
            current_progress.append(progress[current_stages[stage][1]['next'][true_key][2:]].copy())

        stage += 1 

        print_current_stages()

        page.remove_at(0)
        page.add(create_next_active_card())
        page.update()


    #Переход на предидущий этап, обработчик нажатия на конпку "Назад"
    def prev_stage(e):

        global stage, current_stages, current_progress

        stage -= 1

        current_stages = current_stages[:stage + 1]
        current_progress = current_progress[:stage + 1]

        print_current_stages()

        page.remove_at(0)
        page.add(create_next_active_card())
        page.update()


    def to_begining(e):

        global stage, current_stages, current_progress
        #global current_flags

        stage = 0
        current_stages = [['aa1', {'prev': stages['aa1']['prev'], 'next': stages['aa1']['next'], 'attr': {'type':'1'}}]]
        current_progress = [{1: False}]
        #current_flags = {'flag_changes': False, 'manipulations': False}

        print_current_stages()

        page.remove_at(0)
        page.add(create_next_active_card())
        page.update()


    #Загружаем страницу, соответсвующую текущему этапу
    def create_next_active_card():

        global stage, current_stages, current_progress

        if current_stages[stage - 1][0][2:] == '3.2':
            stage = 0
            current_stages = [['aa1', {'prev': stages['aa1']['prev'], 'next': stages['aa1']['next'], 'attr': {'type':'1'}}]]
            current_progress = [{1: False}]


        #Инициализируем контент на данном этапе
        if stage == 0:
            info = [ft.Text("Неотложная помощь на борту воздушного судна", size=24, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER)]
            buttons = [ft.FilledButton(text='Начать', on_click=next_stage, width=300, height=50)]
            navigation = []
            content = info + buttons + navigation

        elif stage == 1:
            info = [i for i in current_stages[stage][1]['attr']['info']]
            buttons = [i for i in current_stages[stage][1]['attr']['buttons']]
            navigation = [ft.Divider(thickness=2), ft.FilledButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), on_click=next_stage, disabled=True, width=300, height=50)]

        else:
            info = [i for i in current_stages[stage][1]['attr']['info']]
            buttons = [i for i in current_stages[stage][1]['attr']['buttons']]
            navigation = [ft.Divider(thickness=2), ft.Row(controls=[ft.FilledButton(content=ft.Text("В начало", text_align=ft.TextAlign.CENTER), on_click=to_begining, bgcolor=ft.Colors.GREY, width=100, height=50),
                                                                    ft.FilledButton(content=ft.Text("Назад", text_align=ft.TextAlign.CENTER), on_click=prev_stage, bgcolor=ft.Colors.RED, width=100, height=50), 
                                                                    ft.OutlinedButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), disabled=True, width=100, height=50)], 
                                                                    alignment=ft.MainAxisAlignment.CENTER,)]
                    
        #Если текущий этап не нулевой
        if stage != 0:
            if current_stages[stage][1]['attr']['type'] == '1':
                total_trues = 1
            else:
                total_trues = len(current_progress[stage])

            #Инициализируем кнопки выбора
            for i in range(len(buttons)):

                if current_stages[stage][1]['attr']['type'] == '1':
                    
                    if current_progress[stage][i + 1]:
                        total_trues -= 1
                        buttons[i] = ft.FilledButton(content=ft.Text(buttons[i].content.value, 
                                                     text_align=ft.TextAlign.CENTER), 
                                                     data=buttons[i].data, 
                                                     on_click=change_btn_state, 
                                                     width=300, 
                                                     height=50)

                    else:
                        buttons[i] = ft.OutlinedButton(content=ft.Text(buttons[i].content.value, text_align=ft.TextAlign.CENTER), 
                                                       data=buttons[i].data, 
                                                       on_click=change_btn_state, 
                                                       width=300, 
                                                       height=50)


                elif current_stages[stage][1]['attr']['type'] == '2':

                    if current_progress[stage][i + 1]:
                        buttons[i] = ft.FilledButton(content=ft.Text('Выполнено', text_align=ft.TextAlign.CENTER), 
                                                     data=buttons[i].data, 
                                                     bgcolor=ft.Colors.GREEN, 
                                                     on_click=change_btn_state, 
                                                     width=300, 
                                                     height=50)
                        total_trues -= 1
                    else:
                        buttons[i] = ft.OutlinedButton(content=ft.Text('Выполнить', text_align=ft.TextAlign.CENTER), 
                                                       data=buttons[i].data, 
                                                       style=ft.ButtonStyle(color=ft.Colors.GREEN), 
                                                       on_click=change_btn_state, 
                                                       width=300, 
                                                       height=50)

            #Формируем контент
            if current_stages[stage][1]['attr']['type'] == '1':
                content = info + buttons + navigation 
            else:
                content = []
                for i in range(len(info)):
                    content.append(info[i])
                    content.append(buttons[i])
                content += navigation
            
            #Инициализируем кнопки навигации
            if total_trues <= 0:

                if stage == 1:
                    content[len(content) - 1] = ft.FilledButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                on_click=next_stage, 
                                                                bgcolor=ft.Colors.GREEN, 
                                                                width=300, height=50)
                else:
                    content[len(content) - 1].controls[len(content[len(content) - 1].controls) - 1] = ft.FilledButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                                                                      on_click=next_stage, 
                                                                                                                      bgcolor=ft.Colors.GREEN, 
                                                                                                                      width=100, height=50)
            else: 
                
                if stage == 1:
                    content[len(content) - 1] = ft.OutlinedButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                  disabled=True, 
                                                                  width=300, height=50)
                else:
                    content[len(content) - 1].controls[len(content[len(content) - 1].controls) - 1] = ft.OutlinedButton(content=ft.Text("Далее", text_align=ft.TextAlign.CENTER), 
                                                                                                                        disabled=True, 
                                                                                                                        width=100, height=50)
                    
        if stage == 0:
            height = len(info) * 80 + len(buttons) * 60
        else:
            info_str_len = 0
            for i in info:
                info_str_len += len(i.value)

                if '\n' in i.value:
                    info_str_len += 28

            height = 10 + ceil(info_str_len / 28) * 30 + len(buttons) * 75 + (len(navigation) - 1) * 90

            if len(info) > 0:
                height += (len(info) - 1) * 40

            if height > 525:
                height = 525

            print(ceil(info_str_len / 28))
            print(height)
        
        return  ft.Card(content=ft.Container(padding=20, content=ft.Column(content, height = height, scroll=ft.ScrollMode.ADAPTIVE, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20)))


    # Сборка начального интерфейса 
    def start_page():

        global autorized
        
        #Загружаем из конфига инфу об авторизации
        with open('config.txt', 'r') as file:  
            encrypted_key = file.read()  

        load_dotenv()

        print('Конфигурация загружена')

        #Если юзер авторизован, то загружаем стартовую страницу, иначе форму авторизации
        if len(encrypted_key) != 0 and decrypt(encrypted_key, os.getenv("SECRET_KEY")) == "authorized_user":
            autorized = True
            print(f'Пользователь авторизован: {autorized}')
            page.add(create_next_active_card())
        else:
            page.add(autorization_card)

        page.update()


    # Обработчик регистрации
    def register_click(e):

        # Сброс сообщений
        error_text.visible = False
        success_text.visible = False
        
        # Проверка валидации
        errors = []
        if len(username.value) < 3 or len(username.value) > 20:
            errors.append("Имя пользователя: 3-20 символов")
            
        if "@" not in email.value or "." not in email.value:
            errors.append("Некорректный email")
            
        if len(password.value) < 6:
            errors.append("Пароль должен быть > 6 символов")
            
        if password.value != confirm_password.value:
            errors.append("Пароли не совпадают")
            
        if errors:
            error_text.value = "\n".join(errors)
            error_text.visible = True
        else:
            success_text.value = "Регистрация успешна!"
            success_text.visible = True
            # Очистка формы
            username.value = ""
            email.value = ""
            password.value = ""
            confirm_password.value = ""
        
        page.update()


    def autorization_click(e):
        with open('config.txt', 'w') as file:  
            file.write(encrypt("authorized_user", os.getenv("SECRET_KEY")))  
        move_to_start()

    def move_to_autorization(e):
        page.remove_at(0)
        page.add(autorization_card)
        page.update()

    def move_to_registration(e):
        page.remove_at(0)
        page.add(registartion_card)
        page.update()

    def move_to_start():
        page.remove_at(0)
        #page.add(active_card)
        page.update()


    #Навигация по меню приложения, обработка изменения "navigation_bar"
    def navigate(e):

        global stage, current_stages, current_progress, current_card

        #print(page.navigation_bar.selected_index)

        if page.navigation_bar.selected_index != current_card:
            page.remove_at(0)

            if page.navigation_bar.selected_index == 0:
                current_card = 0
                page.add(create_next_active_card())

            elif page.navigation_bar.selected_index == 1:
                current_card = 1
                page.add(normatives_card)

            elif page.navigation_bar.selected_index == 2:
                current_card = 2
                page.add(equipment_card)

            elif page.navigation_bar.selected_index == 3:
                current_card = 3
                page.add(info_card)
        
        elif page.navigation_bar.selected_index == current_card and current_card == 0:

            stage = 0
            current_stages = [['aa1', {'prev': stages['aa1']['prev'], 'next': stages['aa1']['next'], 'attr': {'type':'1'}}]]
            current_progress = [{1: False}]
            #current_flags = {'flag_changes': False, 'manipulations': False}

            print_current_stages()

            page.remove_at(0)
            page.add(create_next_active_card())
            page.update()

        
        page.update()

    # Настройки окна
    page.adaptive = True
    page.title = 'Aero Care App'
    page.theme_mode = 'light'
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme = ft.Theme(scrollbar_theme=ft.ScrollbarTheme())

    #Элементы навигации
    page.navigation_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.SCHEMA, label="Главная"),
            ft.NavigationBarDestination(icon=ft.Icons.LIBRARY_BOOKS, label="Нормативные документы"),
            ft.NavigationBarDestination(icon=ft.Icons.MONITOR_HEART, label="Алгоритмы манипуляций, оснащение"),
            ft.NavigationBarDestination(icon=ft.Icons.ASSISTANT, label="Информация для пассажиров"),
        ],
        on_change=navigate
    )

    # Элементы управления
    username = ft.TextField(label="Имя пользователя", hint_text="От 3 до 20 символов", prefix_icon=ft.Icons.PERSON, width=300)
    email = ft.TextField(label="Email", hint_text="user@example.com", prefix_icon=ft.Icons.EMAIL, width=300)
    phone = ft.TextField(label="Телефон", hint_text="+7 990 990-90-90", prefix_icon=ft.Icons.PHONE, width=300)
    password = ft.TextField(label="Пароль", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK, width=300)
    confirm_password = ft.TextField(label="Подтвердите пароль", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK, width=300)
    error_text = ft.Text(color=ft.Colors.RED, visible=False)
    success_text = ft.Text(color=ft.Colors.GREEN, visible=False)

    registartion_card = ft.Card(content=ft.Container(padding=30, content=ft.Column(
        [
            ft.Text("Создать аккаунт", size=24, weight=ft.FontWeight.BOLD),
            username,
            email,
            phone,
            password,
            confirm_password,
            ft.ElevatedButton("Зарегистрироваться", on_click=register_click, icon=ft.Icons.APP_REGISTRATION, width=300, height=50),
            error_text,
            success_text,
            ft.TextButton("Уже есть аккаунт? Войти", on_click=move_to_autorization)
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )))

    autorization_card = ft.Card(content=ft.Container(padding=30, content=ft.Column(
        [
            ft.Text("Войти", size=24, weight=ft.FontWeight.BOLD),
            email,
            password,
            ft.ElevatedButton("Войти", on_click=autorization_click, icon=ft.Icons.APP_REGISTRATION, width=300, height=50),
            ft.TextButton("Зарегистрироватьcя", on_click=move_to_registration)
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )))

    normatives_card = ft.Card(content=ft.Container(padding=30, content=ft.Column(
        [
            ft.Text("Нормативные документы", size=24, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )))

    equipment_card = ft.Card(content=ft.Container(padding=30, content=ft.Column(
        [
            ft.Text("Алгоритмы манипуляций, оснащение", size=24, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )))

    info_card = ft.Card(content=ft.Container(padding=30, content=ft.Column(
        [
            ft.Text("Информация для пассажиров", size=24, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )))

    start_page()

ft.app(target=main, view=ft.AppView.FLET_APP)