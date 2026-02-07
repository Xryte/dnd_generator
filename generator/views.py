from django.shortcuts import render, redirect
import random
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout

def index(request):
    return render(request, 'index.html')

def make_character(request):
    imena = ['Арагорн', 'Леголас', 'Гимли', 'Гендальф', 'Фродо', 'Сэмуайз', 'Мерри', 'Пиппин', 'Дриззт', 'Рейстлин', 'Танси', 'Элминстер', 'Артемис', 'Джарлакс', 'Кельбен', 'Рейвен', 'Страд', 'Виктор', 'Ванси', 'Минск', 'Бу', 'Джахейра', 'Имоен', 'Сэйрен', 'Квара', 'Тиа', 'Лилиан', 'Гарм', 'Хельд', 'Зерин']
    rasy = ['Человек', 'Эльф', 'Дварф', 'Халфлинг', 'Гном', 'Полуэльф', 'Полуорк', 'Тифлинг', 'Драконорожденный', 'Голиаф', 'Аасимар', 'Гензи', 'Кенку', 'Табакси', 'Тортинк', 'Чанглинг', 'Варфоломей', 'Кобольд', 'Ящеролюд', 'Орк', 'Гоблин', 'Хобгоблин', 'Багбир', 'Юань-ти', 'Фирболг']
    klass = ['Воин', 'Волшебник', 'Плут', 'Жрец', 'Следопыт', 'Бард', 'Паладин', 'Чародей', 'Колдун', 'Друид', 'Монах', 'Варвар', 'Изобретатель', 'Кровавый охотник', 'Мистик', 'Псейон', 'Рейнджер', 'Чернокнижник']

    imya = random.choice(imena)
    rasa = random.choice(rasy)
    klass_person = random.choice(klass)

    sila = random.randint(3, 18)
    lovkost = random.randint(3, 18)
    telo = random.randint(3, 18)
    intellect = random.randint(3, 18)
    mudrost = random.randint(3, 18)
    harizma = random.randint(3, 18)

    person = {
        'name': imya,
        'race': rasa,
        'class': klass_person,
        'str': sila,
        'dex': lovkost,
        'con': telo,
        'int': intellect,
        'wis': mudrost,
        'cha': harizma,
    }

    return render(request, 'character.html', {'person': person})

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            return render(request, 'register.html', {'error': 'Пароли не совпадают'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Пользователь уже существует'})

        user = User.objects.create_user(username=username, password=password)
        user.save()

        login(request, user)
        return redirect('/')

    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'login.html', {'error': 'Неверный логин или пароль'})

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('/')

def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    return render(request, 'profile.html', {'user': request.user})