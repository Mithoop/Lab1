from django.http import Http404
from django.shortcuts import render

def home_page(request):
    """Главная страница"""
    return render(request, 'fefu_lab/home.html')

def about_page(request):
    """Страница 'О нас'"""
    return render(request, 'fefu_lab/about.html')

def contact_page(request):
    """Страница контактов"""
    return render(request, 'fefu_lab/contact.html')

def student_profile(request, student_id):
    """Динамический маршрут для профиля студента"""
    # База данных "студентов" для примера
    students = {
        1: {
            "name": "Иван Иванов",
            "group": "Б9120-01.03.02",
            "faculty": "Информационные технологии",
            "course": 3,
            "grades": {
                "Веб-технологии": "Отлично",
                "Базы данных": "Хорошо",
                "Алгоритмы": "Отлично"
            }
        },
        2: {
            "name": "Мария Петрова", 
            "group": "Б9120-01.03.02",
            "faculty": "Информационные технологии",
            "course": 3,
            "grades": {
                "Веб-технологии": "Отлично",
                "Базы данных": "Отлично", 
                "Алгоритмы": "Хорошо"
            }
        },
        3: {
            "name": "Алексей Сидоров",
            "group": "Б9121-01.03.02", 
            "faculty": "Информационные технологии",
            "course": 2,
            "grades": {
                "Веб-технологии": "Хорошо",
                "Базы данных": "Хорошо",
                "Алгоритмы": "Отлично"
            }
        }
    }
    
    # Проверка существования студента
    if student_id not in students:
        raise Http404("Студент с таким ID не найден")
    
    student_data = students[student_id]
    
    # Передаем данные в шаблон
    context = {
        'student_id': student_id,
        'student_data': student_data
    }
    
    return render(request, 'fefu_lab/student_profile.html', context)

def custom_404(request, exception):
    """Кастомная страница 404"""
    return render(request, 'fefu_lab/404.html', status=404)