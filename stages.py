import flet as ft

progress = {'1.1': {1: False, 2: False, 3: False}, 
            '1.4': {1: False, 2: False},
            '1.6': {1: False},
            '2.1': {1: False, 2: False}, 
            '2.2': {1: False, 2: False},
            '3.1': {1: False, 2: False},
            '3.2': {1: False, 2: False},
            '3.3': {1: False, 2: False},
            '3.4': {1: False, 2: False},
            '3.5': {1: False, 2: False},
            '3.6': {1: False, 2: False, 3: False},
            '3.7': {1: False, 2: False, 3: False},
            '3.8': {1: False},
            '4.1': {1: False, 2: False},
            '4.3': {1: False, 2: False},
            '4.5': {1: False, 2: False},
            '5.1': {1: False, 2: False},
            '5.3': {1: False, 2: False},
            '5.4': {1: False, 2: False},
            '5.5': {1: False, 2: False},
            '5.6': {1: False, 2: False},
            '5.7': {1: False, 2: False},
            '6': {1: False},
            '7': {1: False},
            '8.1': {1: False, 2: False, 3: False},
            '9.1': {1: False, 2: False},
            '10.1': {1: False, 2: False},
            '10.3': {1: False, 2: False},
            '11.1': {1: False, 2: False},
            '11.2': {1: False},
            '11.3': {1: False},
            '11.4': {1: False},
            '11.5': {1: False, 2: False, 3: False},
            '11.6': {1: False, 2: False},
            '11.7': {1: False},
            '11.8': {1: False},
            '12.1': {1: False, 2: False},
            '13': {1: False},
            '13.1': {1: False},
            '14.1': {1: False, 2: False},
            '15': {1: False},
            '16.1': {1: False, 2: False, 3: False, 4: False},
            '17.1': {1: False, 2: False, 3: False, 4: False, 5: False, 6: False, 7: False},
            '18.1': {1: False, 2: False},
            '18.3': {1: False, 2: False, 3: False},
            '19.1': {1: False, 2: False},
            '19.2': {1: False, 2: False},
            '19.4': {1: False, 2: False},
            '19.5': {1: False, 2: False},
            '19.6': {1: False, 2: False},
            '19.7': {1: False, 2: False},
            '19.8': {1: False, 2: False},
            '19.9': {1: False, 2: False},
            '20.1': {1: False, 2: False},
            '21': {1: False, 2: False, 3: False},
            '22': {1: False, 2: False, 3: False},
            '22.1': {1: False, 2: False},
            '22.2': {1: False, 2: False},
            '23': {1: False, 2: False},
            '24': {1: False, 2: False},
            '25': {1: False},
            '25.1': {1: False},
            '26': {1: False, 2: False},
            '27.1': {1: False, 2: False},
            '27.1.1': {1: False, 2: False, 3: False},
            '27.2': {1: False, 2: False},
            '27.2.1': {1: False, 2: False},
            '27.3': {1: False},
            '27.3.1': {1: False},
            '27.4': {1: False},
            '27.5': {1: False},
            '27.6': {1: False},
            '28.1': {1: False, 2: False},
            '29.1': {1: False, 2: False},
            '29.2': {1: False, 2: False},
            '30.1': {1: False, 2: False},
}

"""
type - тип строаницы: 1 - простой выбор из одного
                      2 - выполняемая последовательность действий 
                      3 - пока не заню добавлять ли его

next - id слеудющей страницы
"""

stages = {'aa1': {'prev': '', 
                  'next': 'aa1.1', 
                  'attr': ''
            },

          'aa1.1': {'prev': '', 
                  'next': {1: 'aa1.4', 2:'aa1.4', 3:'aa1.4'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Выберете свою роль:", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Пассажир", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Бортпроводник", text_align=ft.TextAlign.CENTER), data=2), 
                                       ft.OutlinedButton(content=ft.Text("Врач", text_align=ft.TextAlign.CENTER), data=3)]}
            },

            'aa1.4': {'prev': '', 
                  'next': {1: 'aa2.1', 2: 'aa1.6'}, 
                  'attr': {'type': '1',
                           'info': [],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Пострадавший один", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Пострадавших несколько", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa1.6': {'prev': '', 
                  'next': {1: 'aa2.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Приоритет пациентам с наружным кровотечением, нарушениями и/или отсутствием сознания, дыхания, кровообращения, детям", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), data=1)]}
            },

            'aa2.1': {'prev': '', 
                  'next': {1: 'aa2.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Устраните (при наличии) угрозу себя и пострадавшего, при необходимости устраните горение", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Пригласите врача из числа пассажиров", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'aa2.2': {'prev': '', 
                  'next': {1: 'aa3.1', 2: 'aa3.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Врач на борту есть?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa3.1': {'prev': '', 
                  'next': {1: 'aa3.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("При необходимости воспользуйтесь средствами индивидуальной защиты (перчатки медицинские, маска медицинская)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выполняйте указания врача", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'aa3.2': {'prev': '', 
                  'next': {1: 'aa1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Предложите врачу доставить аптечку и укладку для оказания первой помощи, приготовьте кислород", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Уточните у врача о наличии необходимости экстренной посадки, оповестите командира судна", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'aa3.3': {'prev': '', 
                  'next': {1: 'aa4.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Попросите второго бортпроводника доставить аптечку и укладку для оказания первой помощи, приготовьте кислород. Не оставляйте пострадавшего без присмотра", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При необходимости воспользуйтесь средствами индивидуальной защиты (перчатки медицинские, маска медицинская)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'aa3.4': {'prev': '', 
                  'next': {1: 'aa4.3'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ba3.4': {'prev': '', 
                  'next': {1: 'ba9.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'bb3.4': {'prev': '', 
                  'next': {1: 'da12.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da3.4': {'prev': '', 
                  'next': {1: 'da11.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db3.4': {'prev': '', 
                  'next': {1: 'db11.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'dc3.4': {'prev': '', 
                  'next': {1: 'da11.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если позволяет ситуация, незамедлительно переместите пациента в буфетно-кухонную стойку", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da3.5': {'prev': '', 
                  'next': {1: 'dc6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките ребенка из кресла. Зафиксируйте шею в нейтральном положении, прижав ребенка к себе", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Незамедлительно переместите ребенка в буфетно-кухонную стойку. Во время транспортировки фиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da3.6': {'prev': '', 
                  'next': {1: 'dd6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Незамедлительно переместите пострадавшего в буфетно-кухонную стойку, зафиксировав шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если транспортировка более 2 минут, остановитесь, выполните 30 компрессий грудной клетки, продолжите движение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da3.7': {'prev': '', 
                  'next': {1: 'db6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осторожно извлеките пациента из кресла. Зафиксируйте шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Незамедлительно переместите пострадавшего в буфетно-кухонную стойку, зафиксировав шею в нейтральном положении", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Если транспортировка более 2 минут, остановитесь, выполните 30 компрессий грудной клетки, сместив матку влево, продолжите движение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da3.8': {'prev': '', 
                  'next': {1: 'da27.2.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите грудную клетку пострадавшего от одежды", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db3.8': {'prev': '', 
                  'next': {1: 'da27.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите грудную клетку пострадавшего от одежды", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'aa4.1': {'prev': '', 
                  'next': {1: 'aa3.4', 2:'ba8.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Наружное кровотечение есть?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa4.3': {'prev': '', 
                  'next': {1: 'aa6', 2:'ad5.5'}, 
                  'attr': {'type': '1',
                           'info': [],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Кровь яркая, пульсирует", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Кровь темная, изливается медленно струёй", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa4.5': {'prev': '', 
                  'next': {1: 'aa5.1', 2:'aa5.5'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Сильное кровотечение из конечности либо отрыв конечности есть?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa5.1': {'prev': '', 
                  'next': {1: 'aa5.4', 2:'aa5.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Наложение жгута/турникета возможно?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ab5.1': {'prev': '', 
                  'next': {1: 'ab5.4', 2:'ab5.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Наложение жгута/турникета возможно?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ac5.1': {'prev': '', 
                  'next': {1: 'ac5.4', 2:'ac5.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Наложение жгута/турникета возможно?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa5.3': {'prev': '', 
                  'next': {1: 'ab5.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осуществите пальцевое прижатие артерии в точке её пульсации выше места ранения (ближе к сердцу). По возможности прижмите артерию к кости", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ab5.3': {'prev': '', 
                  'next': {1: 'ac5.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осуществите пальцевое прижатие артерии в точке её пульсации выше места ранения (ближе к сердцу). По возможности прижмите артерию к кости", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ac5.3': {'prev': '', 
                  'next': {1: 'ad5.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Осуществите пальцевое прижатие артерии в точке её пульсации выше места ранения (ближе к сердцу). По возможности прижмите артерию к кости", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'aa5.4': {'prev': '', 
                  'next': {1: 'ab5.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Наложите жгут/турникет непосредственно на кожу на 5-8 см выше места кровотечения (ближе к сердцу).\n\nЕсли кровотечение продолжается наложите/переложите второй жгут/турникет проксимальнее к предыдущему (ближе к сердцу).", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не накладывайте жгут в нижней 1/3 бедра (над коленом), в области запястья и в нижней 1/3 голени (над лодыжками).\n\nМаксимальное время наложения жгута в тепле – 2 часа.\n\nКаждые 30-40 минут кратковременно (до 5 минут) ослабляйте жгут.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ab5.4': {'prev': '', 
                  'next': {1: 'ac5.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Наложите жгут/турникет непосредственно на кожу на 5-8 см выше места кровотечения (ближе к сердцу).\n\nЕсли кровотечение продолжается наложите/переложите второй жгут/турникет проксимальнее к предыдущему (ближе к сердцу).", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не накладывайте жгут в нижней 1/3 бедра (над коленом), в области запястья и в нижней 1/3 голени (над лодыжками).\n\nМаксимальное время наложения жгута в тепле – 2 часа.\n\nКаждые 30-40 минут кратковременно (до 5 минут) ослабляйте жгут.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ac5.4': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Наложите жгут/турникет непосредственно на кожу на 5-8 см выше места кровотечения (ближе к сердцу).\n\nЕсли кровотечение продолжается наложите/переложите второй жгут/турникет проксимальнее к предыдущему (ближе к сердцу).", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не накладывайте жгут в нижней 1/3 бедра (над коленом), в области запястья и в нижней 1/3 голени (над лодыжками).\n\nМаксимальное время наложения жгута в тепле – 2 часа.\n\nКаждые 30-40 минут кратковременно (до 5 минут) ослабляйте жгут.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'aa5.5': {'prev': '', 
                  'next': {1: 'aa5.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите место ранения от одежды.\n\nУдалите инородные тела. Крупные инородные тела не убирайте из глубокой раны.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Положите на рану несколько слоев стерильной марли (бинта).\n\nПлотно прижмите края раны, одновременно сводя их друг с другом как можно ближе.\n\nПоверх марли (бинта) положите подушечку из свернутой ткани и туго забинтуйте.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ab5.5': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите место ранения от одежды.\n\nУдалите инородные тела. Крупные инородные тела не убирайте из глубокой раны.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Положите на рану несколько слоев стерильной марли (бинта).\n\nПлотно прижмите края раны, одновременно сводя их друг с другом как можно ближе.\n\nПоверх марли (бинта) положите подушечку из свернутой ткани и туго забинтуйте.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ac5.5': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите место ранения от одежды.\n\nУдалите инородные тела. Крупные инородные тела не убирайте из глубокой раны.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Положите на рану несколько слоев стерильной марли (бинта).\n\nПлотно прижмите края раны, одновременно сводя их друг с другом как можно ближе.\n\nПоверх марли (бинта) положите подушечку из свернутой ткани и туго забинтуйте.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ad5.5': {'prev': '', 
                  'next': {1: 'ab5.7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Освободите место ранения от одежды.\n\nУдалите инородные тела. Крупные инородные тела не убирайте из глубокой раны.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Положите на рану несколько слоев стерильной марли (бинта).\n\nПлотно прижмите края раны, одновременно сводя их друг с другом как можно ближе.\n\nПоверх марли (бинта) положите подушечку из свернутой ткани и туго забинтуйте.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'aa5.6': {'prev': '', 
                  'next': {1: 'aa5.7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Через 5 минут ослабьте давление на рану. При отсутствии продолжающегося кровотечения туго забинтуйте рану.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ab5.6': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Через 5 минут ослабьте давление на рану. При отсутствии продолжающегося кровотечения туго забинтуйте рану.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ac5.6': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Через 5 минут ослабьте давление на рану. При отсутствии продолжающегося кровотечения туго забинтуйте рану.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'ad5.6': {'prev': '', 
                  'next': {1: 'aa7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Закройте рану медицинскими салфетками или бинтом. Давление на область раны осуществляйте рукой с силой, достаточной для остановки кровотечения.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Через 5 минут ослабьте давление на рану. При отсутствии продолжающегося кровотечения туго забинтуйте рану.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),]}
            },

            'aa5.7': {'prev': '', 
                  'next': {1: 'aa7', 2:'ab5.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Кровотечение остановлено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ab5.7': {'prev': '', 
                  'next': {1: 'aa7', 2:'ac5.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Кровотечение остановлено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'aa6': {'prev': '', 
                  'next': {1: 'da21'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оповестите командира о необходимости экстренной посадки", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da6': {'prev': '', 
                  'next': {1: 'da21'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оповестите командира о необходимости экстренной посадки", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db6': {'prev': '', 
                  'next': {1: 'da27.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оповестите командира о необходимости экстренной посадки", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dc6': {'prev': '', 
                  'next': {1: 'da11.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оповестите командира о необходимости экстренной посадки", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dd6': {'prev': '', 
                  'next': {1: 'db27.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оповестите командира о необходимости экстренной посадки", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'aa7': {'prev': '', 
                  'next': {1: 'ba8.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("При наличии сознания укройте пострадавшего изотермическим покрывалом/пледом", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'ba8.1': {'prev': '', 
                   'next': {1: 'ba10.3', 2:'ba3.4', 3:'bb3.4'}, 
                   'attr': {'type': '1',
                           'info': [],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Есть сознание, есть дыхание", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет сознания, есть дыхание", text_align=ft.TextAlign.CENTER), data=2),
                                       ft.OutlinedButton(content=ft.Text("Нет сознания, нет дыхания/агональное дыхание", text_align=ft.TextAlign.CENTER), data=3)]}
            },

            'ba9.1': {'prev': '', 
                  'next': {1: 'ba11.1', 2:'ba10.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Генерализированные судороги?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da9.1': {'prev': '', 
                  'next': {1: 'ba11.1', 2:'da20.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Генерализированные судороги?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'db9.1': {'prev': '', 
                  'next': {1: 'ba11.1', 2:'db20.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Генерализированные судороги?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ba10.1': {'prev': '', 
                  'next': {1: 'ba11.4', 2:'bb10.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Дыхательные пути нормально проходимы?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'bb10.1': {'prev': '', 
                  'next': {1: 'da12.1', 2:'ba11.8'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Дыхательные пути нормально проходимы?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'bc10.1': {'prev': '', 
                  'next': {1: 'bb11.4', 2:'bc10.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Дыхательные пути нормально проходимы?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'bd10.1': {'prev': '', 
                  'next': {1: 'ba8.1', 2:'bb11.8'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Дыхательные пути нормально проходимы?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ba10.3': {'prev': '', 
                  'next': {1: 'ca19.9', 2:'da12.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Подозрение на инородное тело в дыхательных путях?\n\n(Внезапно возникший резкий приступообразный кашель)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'bb10.3': {'prev': '', 
                  'next': {1: 'ca19.9', 2:'ba11.5'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Подозрение на инородное тело в дыхательных путях?\n\n(Внезапно возникший резкий приступообразный кашель)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'bc10.3': {'prev': '', 
                  'next': {1: 'ca19.9', 2:'bb11.5'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Подозрение на инородное тело в дыхательных путях?\n\n(Внезапно возникший резкий приступообразный кашель)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ba11.1': {'prev': '', 
                  'next': {1: 'ba11.6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Снимите пациента с кресла, уложите на спину в проход между креслами, обложите пледами, мягкими сумками или подушками ножки кресел и любые острые углы, о которые больной может удариться головой", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Насильно не удерживайте пациента!!!", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da11.2': {'prev': '', 
                  'next': {1: 'da22.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента на пол на спину с приподнятыми ногами", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            '11.3': {'prev': '', 
                  'next': {1: 'first'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента на пол на спину на твёрдую поверхность", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'ba11.4': {'prev': '', 
                  'next': {1: 'da12.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'bb11.4': {'prev': '', 
                  'next': {1: 'ba8.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da11.4': {'prev': '', 
                  'next': {1: 'da6'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db11.4': {'prev': '', 
                  'next': {1: 'db21'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'ba11.5': {'prev': '', 
                  'next': {1: 'bb10.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'bb11.5': {'prev': '', 
                  'next': {1: 'bd10.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da11.5': {'prev': '', 
                  'next': {1: 'da27.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'db11.5': {'prev': '', 
                  'next': {1: 'bd10.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'dc11.5': {'prev': '', 
                  'next': {1: 'da27.1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'db11.5': {'prev': '', 
                  'next': {1: 'db27.1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Запрокиньте назад голову (разогните в шейном отделе)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Откройте рот пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выдвиньте нижнюю челюсть и удалите все видимые инородные тела (не помещайте пальцы за зубы!)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'ba11.6': {'prev': '', 
                  'next': {1: 'ba11.7'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Не помещайте пальцы в рот (за зубы) пациента!!!", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не пытайтесь насильно разжимать зубы для профилактики прикусывания языка!", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ba11.7': {'prev': '', 
                  'next': {1: 'bc10.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Дождитесь прекращения судорог", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'ba11.8': {'prev': '', 
                  'next': {1: 'da12.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Установите орофарингеальный воздуховод", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'bb11.8': {'prev': '', 
                  'next': {1: 'ba8.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Установите орофарингеальный воздуховод", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da12.1': {'prev': '', 
                  'next': {1: 'da13', 2:'da18.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Пульс на сонной артерии", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Отчетливый", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Резко ослаблен или отсутствует", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da13': {'prev': '', 
                  'next': {1: 'da14.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подсоедините пульсоксиметр", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da13.1': {'prev': '', 
                  'next': {1: 'da17.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подсоедините тонометр, измерьте артериальное давление либо попросите помощи пассажиров, умеющих измерять артериальное давление", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da14.1': {'prev': '', 
                  'next': {1: 'da13.1', 2:'da15'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("SpO2 более 88%?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da15': {'prev': '', 
                  'next': {1: 'da13.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подключите к пациенту кислород (при наличии возможности)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db15': {'prev': '', 
                  'next': {1: 'dc11.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подключите к пациенту кислород (при наличии возможности)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dc15': {'prev': '', 
                  'next': {1: 'dc27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подключите к пациенту кислород (при наличии возможности)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dd15': {'prev': '', 
                  'next': {1: 'db11.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Подключите к пациенту кислород (при наличии возможности)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da16.1': {'prev': '', 
                   'next': {1: 'da26', 2:'da9.1', 3:'db9.1', 4:'da18.3'}, 
                   'attr': {'type': '1',
                           'info': [ft.Text("Артериальное давление", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Нормальное", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выше 180/120 мм. рт. ст", text_align=ft.TextAlign.CENTER), data=2),
                                       ft.OutlinedButton(content=ft.Text("Ниже 80/40 мм. рт. ст.", text_align=ft.TextAlign.CENTER), data=3),
                                       ft.OutlinedButton(content=ft.Text("Не определяется", text_align=ft.TextAlign.CENTER), data=4)]}
            },

            'da17.1': {'prev': '', 
                   'next': {1: 'da16.1'}, 
                   'attr': {'type': '1',
                           'info': [],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Примерный возраст до 1 года\nПримерный вес до 10 кг", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст 1-3 года\nПримерный вес 10-15 к", text_align=ft.TextAlign.CENTER), data=2),
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст 3-7 лет\nПримерный вес 15-20 кг", text_align=ft.TextAlign.CENTER), data=3),
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст 7-10 лет\nПримерный вес 20-30 кг", text_align=ft.TextAlign.CENTER), data=4),
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст старше 10 лет\nПримерный вес  30-50 кг", text_align=ft.TextAlign.CENTER), data=5),
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст старше 10 лет\nПримерный более 50-90 кг", text_align=ft.TextAlign.CENTER), data=6),
                                       ft.OutlinedButton(content=ft.Text("Примерный возраст старше 10 лет\nПримерный вес более 90 кг", text_align=ft.TextAlign.CENTER), data=7)]}
            },

            'ca18.1': {'prev': '', 
                  'next': {1: 'ca19.6', 2:'ca19.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Пациент старше 1 года?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da18.3': {'prev': '', 
                   'next': {1: 'da3.5', 2:'da3.6', 3:'da3.7'}, 
                   'attr': {'type': '1',
                           'info': [],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Пострадавший младше 1 года", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Пострадавший старше 1 года?", text_align=ft.TextAlign.CENTER), data=2),
                                       ft.OutlinedButton(content=ft.Text("Беременная пострадавшая?", text_align=ft.TextAlign.CENTER), data=3)]}
            },

            'ca19.1': {'prev': '', 
                  'next': {1: 'cc19.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Положите ребенка себе на руку в положение лицом вниз (голова ниже его туловища и конечностей)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Голову ребенка удерживайте за нижнюю челюсть пальцами.\nСледите, чтобы рот ребенка не был закрыт вашей ладонью. Похлопайте до 5 раз основанием свободной ладони по спине между лопатками", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.2': {'prev': '', 
                  'next': {1: 'ba8.1', 2:'ca19.7'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Нормальное дыхание восстановилось, инородное тело удалено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'cb19.2': {'prev': '', 
                  'next': {1: 'ba8.1', 2:'ca19.8'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Нормальное дыхание восстановилось, инородное тело удалено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'cc19.2': {'prev': '', 
                  'next': {1: 'ba8.1', 2:'ca19.4'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Нормальное дыхание восстановилось, инородное тело удалено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'cd19.2': {'prev': '', 
                  'next': {1: 'ba8.1', 2:'ca19.5'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Нормальное дыхание восстановилось, инородное тело удалено?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'ca19.4': {'prev': '', 
                  'next': {1: 'cd19.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Переверните ребенка на спину лицом вверх на другую руку, используя бедро или колено для поддержки.\nГолову ребенка поддерживайте рукой, (голова ниже туловища)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Надавите двумя пальцами (указательным и средним) между сосками 5 раз", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.5': {'prev': '', 
                  'next': {1: 'ba8.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте чередовать 5 хлопков по спине и 5 нажатий на грудную клетку до тех пор, пока инородное тело не будет удалено или ребенок не потеряет сознание.", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("В случае потери ребенком сознания начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.6': {'prev': '', 
                  'next': {1: 'ca19.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Встаньте позади пострадавшего, наклоните его вперед (маленького ребенка положите к себе на колени в положение лицом вниз)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Основанием ладони нанесите до 5 резких ударов между лопатками", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.7': {'prev': '', 
                  'next': {1: 'cb19.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Встаньте позади пострадавшего, обхватите его руками, поместите кулак своей руки чуть выше его пупка", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Обхватите кулак второй рукой и произведите резкий толчок в направлении внутрь и вверх (прием Геймлиха). При необходимости повторите прием 5 раз", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.8': {'prev': '', 
                  'next': {1: 'ba8.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте чередовать 5 хлопков по спине и 5 выполнений приема Геймлиха до тех пор, пока инородное тело не будет удалено или пострадавший не потеряет сознание", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("В случае потери сознания начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'ca19.9': {'prev': '', 
                  'next': {1: 'ca18.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("ЗАПРЕЩЕНО!\nПытаться самостоятельно достать инородное тело в дыхательных путях пальцами вслепую", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("ЗАПРЕЩЕНО!\nПросить пациента делать усиленные дыхательные движения носом (вдохи/выдохи)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da20.1': {'prev': '', 
                  'next': {1: 'da22', 2:'da3.4'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Пациент в сознании?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'db20.1': {'prev': '', 
                  'next': {1: 'dc3.4', 2:'db3.4'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Пациент в сознании?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da21': {'prev': '', 
                  'next': {1: 'da25'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оценивайте дыхание, пульс и SpO2 непрерывно, артериальное давление не реже раза в 5 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При снижении SpO2 ниже 88% при нормальном дыхании присоедините кислород", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При прекращении дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД, начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'db21': {'prev': '', 
                  'next': {1: 'db25'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оценивайте дыхание, пульс и SpO2 непрерывно, артериальное давление не реже раза в 5 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При снижении SpO2 ниже 88% при нормальном дыхании присоедините кислород", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При прекращении дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД, начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'dc21': {'prev': '', 
                  'next': {1: 'da25.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оценивайте дыхание, пульс и SpO2 непрерывно, артериальное давление не реже раза в 5 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При снижении SpO2 ниже 88% при нормальном дыхании присоедините кислород", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При прекращении дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД, начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'dd21': {'prev': '', 
                  'next': {1: 'db25.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Оценивайте дыхание, пульс и SpO2 непрерывно, артериальное давление не реже раза в 5 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При снижении SpO2 ниже 88% при нормальном дыхании присоедините кислород", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При прекращении дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД, начинайте проводить сердечно-легочную реанимацию и Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da22': {'prev': '', 
                  'next': {1: 'da23'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уберите яркий свет, обеспечьте покой, опустите спинку кресла, расстегните ворот одежды пострадавшего", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Включите индивидуальный кондиционер, направьте поток на лицо пострадавшего", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Уточните, успел ли пострадавший принять какие/либо препараты, помогите принять имеющиеся «на руках» препараты»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da22.1': {'prev': '', 
                  'next': {1: 'da22.2'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Расстегните ворот одежды пострадавшего", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Уточните, успел ли пострадавший принять какие/либо препараты, помогите принять имеющиеся «на руках» препараты", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da22.2': {'prev': '', 
                  'next': {1: 'db24'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Дайте пострадавшему съесть что-нибудь соленое, приготовьте для него горячий кофе или чай с сахаром", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Уточните, успел ли пострадавший принять какие/либо препараты от артериальной гипотонии, помогите принять имеющиеся «на руках» препараты", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da23': {'prev': '', 
                  'next': {1: 'da24'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("При головной боли предложите взрослому пассажиру дать 1-2 таблетки анальгина (метамизол натрия)", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не разрешайте пострадавшему ходить и проявлять какую-либо физическую активность. Укройте пледом ноги (предложите пластиковую бутылку с горячей водой)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da24': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уточняйте о самочувствии пациента, измеряйте артериальное давление, частоту пульса и дыхания каждые 15-20 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При утрате сознания, судорогах, развитии болевого синдрома, нарушениях дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db24': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уточняйте о самочувствии пациента, измеряйте артериальное давление, частоту пульса и дыхания каждые 15-20 минут", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При утрате сознания, судорогах, развитии болевого синдрома, нарушениях дыхания, резком ослаблении или отсутствии пульса, невозможности определения АД Нажмите «В начало»", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da25': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Если у пациента восстановилось сознание не разрешайте ему вставать не менее 15 минут после нормализации дыхания, и давления, уточните жалобы", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db25': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Если у пациента восстановилось сознание не разрешайте ему вставать не менее 15 минут после нормализации дыхания, и давления, уточните жалобы", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da25.1': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Если у пациента восстановилось сознание не разрешайте ему вставать, уточняйте жалобы", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db25.1': {'prev': '', 
                  'next': {1: 'da26'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Если у пациента восстановилось сознание не разрешайте ему вставать, уточняйте жалобы", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da26': {'prev': '', 
                  'next': {1: 'aa1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Заполните бланк оказания помощи на борту воздушного судна", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Передайте пострадавшего врачу (бригаде скорой медицинской помощи), опишите детали произошедшего", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db26': {'prev': '', 
                  'next': {1: 'aa1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Заполните бланк оказания помощи на борту воздушного судна", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Передайте пострадавшего врачу (бригаде скорой медицинской помощи), опишите детали произошедшего", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'dc26': {'prev': '', 
                  'next': {1: 'aa1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Заполните бланк оказания помощи на борту воздушного судна", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Передайте пострадавшего врачу (бригаде скорой медицинской помощи), опишите детали произошедшего", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'dd26': {'prev': '', 
                  'next': {1: 'aa1.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Заполните бланк оказания помощи на борту воздушного судна", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Передайте пострадавшего врачу (бригаде скорой медицинской помощи), опишите детали произошедшего", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da27.1': {'prev': '', 
                  'next': {1: 'db3.8'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Приложите маску для проведения искусственного дыхания к лицу ребенка согласно инструкции\n\nЕсли необходимо, зажмите нос ребенка", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выполните 5 искусственных вдохов\n\nДелайте каждый вдох в течение 1 секунды, чтобы грудь заметно приподнималась", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da27.1.1': {'prev': '', 
                  'next': {1: 'da27.3.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Приложите маску с обратным клапаном к лицу пациента согласно инструкции", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выполните 2 искусственных вдоха\n\nДелайте каждый вдох в течение 1 секунды, чтобы грудь заметно приподнималась", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Пауза в компрессиях грудной клетки для двух вдохов – 5 секунд", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'db27.1.1': {'prev': '', 
                  'next': {1: 'dc27.3.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Приложите маску с обратным клапаном к лицу пациента согласно инструкции", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Выполните 2 искусственных вдоха\n\nДелайте каждый вдох в течение 1 секунды, чтобы грудь заметно приподнималась", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Пауза в компрессиях грудной клетки для двух вдохов – 5 секунд", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=3)]}
            },

            'da27.2': {'prev': '', 
                  'next': {1: 'da27.3'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Встаньте на колени сбоку от пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Начните компрессии грудной клетки (ориентир – середина грудины):\nчастота компрессий 100-120 в мин.;\nГлубина компрессий у детей – не менее 1/3 переднезаднего расстояния грудной клетки лежащего ребенка (3/4 см);\nПаузы между компрессиями не более 10 сек.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db27.2': {'prev': '', 
                  'next': {1: 'dd15'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Встаньте на колени сбоку от пациента", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Начните компрессии грудной клетки (ориентир – середина грудины):\nчастота компрессий 100-120 в мин.;\nГлубина компрессий у детей – не менее 1/3 переднезаднего расстояния грудной клетки лежащего ребенка (3/4 см);\nПаузы между компрессиями не более 10 сек.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da27.2.1': {'prev': '', 
                  'next': {1: 'db15'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Встаньте на колени сбоку от пострадавшей", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Начните компрессии грудной клетки (ориентир – середина грудины), смещая матку влево:\nчастота компрессий 100-120 в мин.;\nглубина компрессий у взрослых – 5-6 см;\nПаузы между компрессиями не более 10 сек.", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da27.3': {'prev': '', 
                  'next': {1: 'dc15'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 15/2 (30/2, если один реаниматор) в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db27.3': {'prev': '', 
                  'next': {1: 'db27.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 15/2 (30/2, если один реаниматор) в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da27.3.1': {'prev': '', 
                  'next': {1: 'da27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 30:2 в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db27.3.1': {'prev': '', 
                  'next': {1: 'da27.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 30:2 в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dc27.3.1': {'prev': '', 
                  'next': {1: 'de27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 30:2 в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dd27.3.1': {'prev': '', 
                  'next': {1: 'dc27.5'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте компрессии грудной клетки и искусственные вдохи в соотношении 30:2 в течение 2 минут", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da27.4': {'prev': '', 
                  'next': {1: 'da28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db27.4': {'prev': '', 
                  'next': {1: 'db28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dc27.4': {'prev': '', 
                  'next': {1: 'dc28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dd27.4': {'prev': '', 
                  'next': {1: 'dd28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'de27.4': {'prev': '', 
                  'next': {1: 'de28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'df27.4': {'prev': '', 
                  'next': {1: 'df28.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Через 2 минуты выполните оценку пульсации на сонной артерии и дыхания (не более 10 секунд)", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da27.5': {'prev': '', 
                  'next': {1: 'db27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Каждые 2-3 минуты при проведении компрессий и искусственных вдохов меняйтесь местами", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'db27.5': {'prev': '', 
                  'next': {1: 'dd27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Каждые 2-3 минуты при проведении компрессий и искусственных вдохов меняйтесь местами", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'dc27.5': {'prev': '', 
                  'next': {1: 'df27.4'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Каждые 2-3 минуты при проведении компрессий и искусственных вдохов меняйтесь местами", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da27.6': {'prev': '', 
                  'next': {1: 'da3.8'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Сместите беременную матку влево с помощью рук или, подложив под правое бедро беременной валик, поверните её на 30 градусов влево. Обеспечьте возвышенное положение ног пострадавшей", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1)]}
            },

            'da28.1': {'prev': '', 
                  'next': {1: 'da29.1', 2:'db27.3.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'db28.1': {'prev': '', 
                  'next': {1: 'da29.1', 2:'da29.2'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'dc28.1': {'prev': '', 
                  'next': {1: 'db29.1', 2:'db27.3'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'dd28.1': {'prev': '', 
                  'next': {1: 'db29.1', 2:'db29.2'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'de28.1': {'prev': '', 
                  'next': {1: 'db29.1', 2:'dd27.3.1'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'df28.1': {'prev': '', 
                  'next': {1: 'db29.1', 2:'dc29.2'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Отчетливый пульс на сонной артерии, самостоятельное дыхание восстановились?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'da29.1': {'prev': '', 
                  'next': {1: 'dc21'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не оставляйте пациента без присмотра. Непрерывно оценивайте дыхание, пульс на сонной артерии. Будьте готовы к возобновлению СЛР", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db29.1': {'prev': '', 
                  'next': {1: 'dd21'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Уложите пациента в стабильное боковое положение", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("Не оставляйте пациента без присмотра. Непрерывно оценивайте дыхание, пульс на сонной артерии. Будьте готовы к возобновлению СЛР", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da29.2': {'prev': '', 
                  'next': {1: 'da30.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте реанимационные мероприятия до восстановления дыхания и кровообращения / появления признаков биологической смерти либо до передачи пострадавшего врачу", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При восстановлении дыхания и кровообращения уложите пострадавшего в стабильное боковое положение, обеспечьте непрерывный мониторинг Будьте готовы к возобновлению СЛР", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'db29.2': {'prev': '', 
                  'next': {1: 'db30.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте реанимационные мероприятия до восстановления дыхания и кровообращения / появления признаков биологической смерти либо до передачи пострадавшего врачу", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При восстановлении дыхания и кровообращения уложите пострадавшего в стабильное боковое положение, обеспечьте непрерывный мониторинг Будьте готовы к возобновлению СЛР", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'dc29.2': {'prev': '', 
                  'next': {1: 'dc30.1'}, 
                  'attr': {'type': '2',
                           'info': [ft.Text("Продолжайте реанимационные мероприятия до восстановления дыхания и кровообращения / появления признаков биологической смерти либо до передачи пострадавшего врачу", size=20, text_align=ft.TextAlign.CENTER),
                                    ft.Text("При восстановлении дыхания и кровообращения уложите пострадавшего в стабильное боковое положение, обеспечьте непрерывный мониторинг Будьте готовы к возобновлению СЛР", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=1),
                                       ft.OutlinedButton(content=ft.Text("Выполнить", text_align=ft.TextAlign.CENTER), style=ft.ButtonStyle(color=ft.Colors.GREEN), data=2)]}
            },

            'da30.1': {'prev': '', 
                  'next': {1: 'da26', 2:'db26'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Реанимационные мероприятия успешны, сознание восстановилось?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'db30.1': {'prev': '', 
                  'next': {1: 'da26', 2:'dc26'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Реанимационные мероприятия успешны, сознание восстановилось?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },

            'dc30.1': {'prev': '', 
                  'next': {1: 'da26', 2:'dd26'}, 
                  'attr': {'type': '1',
                           'info': [ft.Text("Реанимационные мероприятия успешны, сознание восстановилось?", size=20, text_align=ft.TextAlign.CENTER)],
                           'buttons': [ft.OutlinedButton(content=ft.Text("Да", text_align=ft.TextAlign.CENTER), data=1), 
                                       ft.OutlinedButton(content=ft.Text("Нет", text_align=ft.TextAlign.CENTER), data=2)]}
            },
}