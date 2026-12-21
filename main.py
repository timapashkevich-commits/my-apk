import json
import math
import os
import random
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle, Triangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget

# 10 Арен и награды Дороги славы
ARENAS = [
    {"id": 1,  "name": "Арена 1: Учебный лагерь",      "trophies": 0,    "c1": (0.44, 0.72, 0.28, 1), "c2": (0.39, 0.65, 0.23, 1), "path": (0.82, 0.72, 0.52, 1)},
    {"id": 2,  "name": "Арена 2: Гоблинский стадион",   "trophies": 100,  "c1": (0.48, 0.70, 0.25, 1), "c2": (0.41, 0.62, 0.20, 1), "path": (0.76, 0.64, 0.44, 1)},
    {"id": 3,  "name": "Арена 3: Костяная яма",         "trophies": 250,  "c1": (0.78, 0.67, 0.46, 1), "c2": (0.71, 0.60, 0.39, 1), "path": (0.64, 0.52, 0.34, 1)},
    {"id": 4,  "name": "Арена 4: Варварская арена",     "trophies": 450,  "c1": (0.54, 0.60, 0.68, 1), "c2": (0.47, 0.53, 0.61, 1), "path": (0.68, 0.64, 0.58, 1)},
    {"id": 5,  "name": "Арена 5: Долина чар",           "trophies": 700,  "c1": (0.42, 0.35, 0.58, 1), "c2": (0.35, 0.28, 0.51, 1), "path": (0.56, 0.48, 0.70, 1)},
    {"id": 6,  "name": "Арена 6: Мастерская строителя", "trophies": 1000, "c1": (0.71, 0.51, 0.35, 1), "c2": (0.61, 0.44, 0.29, 1), "path": (0.50, 0.38, 0.28, 1)},
    {"id": 7,  "name": "Арена 7: Королевская арена",    "trophies": 1350, "c1": (0.29, 0.49, 0.35, 1), "c2": (0.24, 0.41, 0.29, 1), "path": (0.85, 0.78, 0.55, 1)},
    {"id": 8,  "name": "Арена 8: Ледяной пик",          "trophies": 1750, "c1": (0.50, 0.78, 0.89, 1), "c2": (0.42, 0.71, 0.82, 1), "path": (0.75, 0.90, 0.98, 1)},
    {"id": 9,  "name": "Арена 9: Арена в джунглях",     "trophies": 2200, "c1": (0.22, 0.40, 0.25, 1), "c2": (0.17, 0.32, 0.20, 1), "path": (0.58, 0.46, 0.30, 1)},
    {"id": 10, "name": "Арена 10: Легендарная арена",   "trophies": 2700, "c1": (0.31, 0.36, 0.46, 1), "c2": (0.24, 0.28, 0.36, 1), "path": (0.78, 0.68, 0.36, 1)},
]

# Сундуки на Дороге славы (порог трофеев, тип сундука, множитель наград)
ROAD_CHESTS = [
    {"id": "c_0",   "trophies": 0,    "name": "Стартовый сундук",     "tier": 1},
    {"id": "c_50",  "trophies": 50,   "name": "Серебряный сундук",    "tier": 1},
    {"id": "c_100", "trophies": 100,  "name": "Сундук Арены 2",       "tier": 2},
    {"id": "c_180", "trophies": 180,  "name": "Золотой сундук",       "tier": 2},
    {"id": "c_250", "trophies": 250,  "name": "Сундук Арены 3",       "tier": 3},
    {"id": "c_350", "trophies": 350,  "name": "Магический сундук",    "tier": 3},
    {"id": "c_450", "trophies": 450,  "name": "Сундук Арены 4",       "tier": 4},
    {"id": "c_600", "trophies": 600,  "name": "Королевский сундук",   "tier": 4},
    {"id": "c_700", "trophies": 700,  "name": "Сундук Арены 5",       "tier": 5},
    {"id": "c_1000","trophies": 1000, "name": "Сундук Строителя",     "tier": 6},
    {"id": "c_1350","trophies": 1350, "name": "Сундук Королей",       "tier": 7},
    {"id": "c_1750","trophies": 1750, "name": "Ледяной сундук",       "tier": 8},
    {"id": "c_2200","trophies": 2200, "name": "Сундук Джунглей",      "tier": 9},
    {"id": "c_2700","trophies": 2700, "name": "Легендарный сундук",   "tier": 10},
]

TOWERS = {
    "Принцесса": {"arena": 1, "hp": 1400, "dmg": 38, "cd": 0.70, "range": 0.26, "color": (0.23, 0.51, 0.96, 1), "desc": "Баланс и дальность"},
    "Канонир":   {"arena": 3, "hp": 1250, "dmg": 95, "cd": 1.30, "range": 0.24, "color": (0.96, 0.62, 0.04, 1), "desc": "Мощный залп"},
    "Герцогиня": {"arena": 5, "hp": 1550, "dmg": 24, "cd": 0.35, "range": 0.23, "color": (0.93, 0.28, 0.60, 1), "desc": "Быстрые кинжалы"},
    "Повар":     {"arena": 7, "hp": 1300, "dmg": 30, "cd": 0.80, "range": 0.24, "color": (0.06, 0.73, 0.51, 1), "desc": "Лечит союзников"},
}

CARDS = {}

UNITS_DATA = [
    ["Рыцарь", 1, 3, 360, 40, 0.09, 0.04, 0.028, (0.75,0.80,0.88,1), 1, False, "all", 0, "knight"],
    ["Лучницы", 1, 3, 140, 26, 0.10, 0.22, 0.022, (1.0,0.41,0.71,1), 2, False, "all", 0, "archer"],
    ["Гигант", 1, 5, 950, 70, 0.06, 0.05, 0.038, (0.85,0.55,0.25,1), 1, False, "buildings", 0, "giant"],
    ["Мини-П.Е.К.К.А", 1, 4, 340, 120, 0.11, 0.04, 0.028, (0.20,0.28,0.42,1), 1, False, "all", 0, "pekka"],
    ["Мушкетер", 1, 4, 220, 55, 0.09, 0.26, 0.024, (0.58,0.44,0.86,1), 1, False, "all", 0, "archer"],
    ["Гоблины", 2, 2, 85, 30, 0.13, 0.03, 0.018, (0.20,0.80,0.20,1), 4, False, "all", 0, "goblin"],
    ["Гоблины-копейщики", 2, 2, 65, 20, 0.13, 0.19, 0.018, (0.40,0.80,0.0,1), 3, False, "all", 0, "goblin"],
    ["Миньоны", 2, 3, 110, 28, 0.12, 0.06, 0.021, (0.22,0.42,0.90,1), 3, True, "all", 0, "minion"],
    ["Валькирия", 2, 4, 440, 48, 0.09, 0.05, 0.030, (0.95,0.45,0.10,1), 1, False, "all", 0.07, "valk"],
    ["Принц", 2, 5, 480, 95, 0.12, 0.05, 0.031, (1.0,0.84,0.0,1), 1, False, "all", 0, "knight"],
    ["Скелеты", 3, 1, 65, 22, 0.12, 0.03, 0.015, (0.95,0.95,0.92,1), 3, False, "all", 0, "skeleton"],
    ["Подрывник", 3, 2, 120, 45, 0.09, 0.19, 0.020, (0.86,0.86,0.86,1), 1, False, "all", 0.06, "skeleton"],
    ["Армия скелетов", 3, 3, 55, 18, 0.12, 0.03, 0.014, (0.96,0.96,0.96,1), 10, False, "all", 0, "skeleton"],
    ["Дракончик", 3, 4, 340, 42, 0.10, 0.18, 0.030, (0.22,0.68,0.32,1), 1, True, "all", 0.06, "dragon"],
    ["Ведьма", 3, 5, 260, 34, 0.09, 0.22, 0.025, (0.54,0.17,0.89,1), 1, False, "all", 0.05, "archer"],
    ["Гигантский скелет", 3, 6, 880, 65, 0.07, 0.05, 0.036, (0.90,0.91,0.92,1), 1, False, "all", 0.07, "giant"],
    ["Варвары", 4, 5, 210, 36, 0.09, 0.04, 0.023, (0.96,0.64,0.38,1), 5, False, "all", 0, "knight"],
    ["Таран", 4, 4, 310, 85, 0.12, 0.04, 0.028, (0.63,0.32,0.18,1), 1, False, "buildings", 0, "giant"],
    ["Всадник на кабане", 4, 4, 420, 65, 0.14, 0.04, 0.029, (0.55,0.27,0.07,1), 1, False, "buildings", 0, "hog"],
    ["Орда миньонов", 4, 5, 110, 28, 0.12, 0.06, 0.020, (0.11,0.31,0.85,1), 6, True, "all", 0, "minion"],
    ["П.Е.К.К.А", 4, 7, 1150, 160, 0.06, 0.05, 0.040, (0.16,0.20,0.30,1), 1, False, "all", 0, "pekka"],
    ["Адская гончая", 4, 7, 1100, 35, 0.07, 0.08, 0.038, (0.73,0.11,0.11,1), 1, True, "buildings", 0, "dragon"],
    ["Огненный дух", 5, 1, 75, 65, 0.15, 0.05, 0.017, (1.0,0.27,0.0,1), 1, False, "all", 0.07, "spirit"],
    ["Электродух", 5, 1, 75, 45, 0.15, 0.05, 0.017, (0.22,0.74,0.97,1), 1, False, "all", 0.06, "spirit"],
    ["Летучие мыши", 5, 2, 55, 22, 0.14, 0.04, 0.015, (0.29,0.0,0.51,1), 5, True, "all", 0, "minion"],
    ["Маг", 5, 5, 220, 65, 0.09, 0.23, 0.024, (1.0,0.39,0.28,1), 1, False, "all", 0.07, "archer"],
    ["Пламенный дракон", 5, 4, 360, 75, 0.09, 0.16, 0.027, (0.86,0.15,0.15,1), 1, True, "all", 0, "dragon"],
    ["Громовержец", 5, 4, 230, 52, 0.10, 0.21, 0.024, (0.01,0.52,0.78,1), 1, False, "all", 0.05, "archer"],
    ["Ночная ведьма", 5, 4, 290, 68, 0.09, 0.05, 0.025, (0.35,0.11,0.53,1), 1, False, "all", 0, "valk"],
    ["Магический лучник", 5, 4, 190, 44, 0.10, 0.28, 0.022, (0.18,0.83,0.75,1), 1, False, "all", 0, "archer"],
    ["Ведьмина бабушка", 5, 4, 185, 42, 0.09, 0.23, 0.022, (0.96,0.45,0.71,1), 1, False, "all", 0, "archer"],
    ["Мегаминьон", 6, 3, 260, 72, 0.09, 0.06, 0.025, (0.12,0.23,0.54,1), 1, True, "all", 0, "minion"],
    ["Летучка", 6, 4, 200, 52, 0.10, 0.25, 0.024, (0.57,0.25,0.05,1), 1, True, "all", 0, "minion"],
    ["Скелеты-бочконесуны", 6, 3, 170, 45, 0.12, 0.04, 0.023, (0.85,0.47,0.02,1), 1, True, "buildings", 0.06, "minion"],
    ["Шар", 6, 5, 520, 175, 0.08, 0.05, 0.032, (0.94,0.27,0.27,1), 1, True, "buildings", 0, "dragon"],
    ["Шахтер", 6, 3, 350, 45, 0.11, 0.04, 0.024, (0.79,0.54,0.02,1), 1, False, "all", 0, "knight"],
    ["Спарки", 6, 6, 450, 260, 0.07, 0.20, 0.032, (0.02,0.71,0.83,1), 1, False, "all", 0.08, "pekka"],
    ["Могучий шахтер", 6, 4, 680, 85, 0.09, 0.05, 0.030, (0.71,0.33,0.04,1), 1, False, "all", 0, "giant"],
    ["Берсерк", 6, 2, 220, 36, 0.12, 0.04, 0.022, (0.98,0.45,0.09,1), 1, False, "all", 0, "valk"],
    ["Меха-гоблин", 6, 4, 410, 56, 0.09, 0.05, 0.028, (0.40,0.64,0.05,1), 1, False, "all", 0, "pekka"],
    ["Королевские рекруты", 7, 7, 220, 34, 0.09, 0.05, 0.022, (0.39,0.45,0.55,1), 6, False, "all", 0, "knight"],
    ["Королевские кабаны", 7, 5, 240, 35, 0.13, 0.04, 0.022, (0.85,0.47,0.02,1), 4, False, "buildings", 0, "hog"],
    ["Три мушкетера", 7, 9, 220, 55, 0.09, 0.26, 0.023, (0.49,0.13,0.81,1), 3, False, "all", 0, "archer"],
    ["Темный принц", 7, 4, 420, 62, 0.11, 0.05, 0.029, (0.12,0.16,0.22,1), 1, False, "all", 0.06, "pekka"],
    ["Стражи", 7, 3, 145, 30, 0.11, 0.05, 0.021, (0.80,0.84,0.88,1), 3, False, "all", 0, "skeleton"],
    ["Королевский гигант", 7, 6, 920, 78, 0.06, 0.23, 0.038, (0.92,0.70,0.03,1), 1, False, "buildings", 0, "giant"],
    ["Королевский призрак", 7, 3, 340, 58, 0.11, 0.05, 0.026, (0.43,0.91,0.72,1), 1, False, "all", 0.06, "knight"],
    ["Принцесса", 7, 3, 120, 42, 0.09, 0.32, 0.021, (0.96,0.25,0.37,1), 1, False, "all", 0.06, "archer"],
    ["Маленький принц", 7, 3, 250, 48, 0.09, 0.22, 0.022, (0.22,0.74,0.97,1), 1, False, "all", 0, "archer"],
    ["Королевская повариха", 7, 4, 320, 40, 0.09, 0.19, 0.024, (0.06,0.73,0.51,1), 1, False, "all", 0, "valk"],
    ["Ледяной дух", 8, 1, 75, 35, 0.15, 0.05, 0.017, (0.73,0.90,0.99,1), 1, False, "all", 0.06, "spirit"],
    ["Дух исцеления", 8, 1, 75, 30, 0.15, 0.05, 0.017, (1.0,0.94,0.54,1), 1, False, "all", 0.06, "spirit"],
    ["Ледяной голем", 8, 2, 380, 22, 0.07, 0.04, 0.028, (0.88,0.95,1.0,1), 1, False, "buildings", 0, "giant"],
    ["Боевая целительница", 8, 4, 460, 42, 0.09, 0.05, 0.026, (0.99,0.88,0.28,1), 1, False, "all", 0, "valk"],
    ["Целительница-воин", 8, 4, 450, 44, 0.09, 0.05, 0.026, (0.99,0.88,0.28,1), 1, False, "all", 0, "valk"],
    ["Дровосек", 8, 4, 360, 72, 0.14, 0.04, 0.026, (0.75, 0.52, 0.99, 1), 1, False, "all", 0, "knight"],
    ["Вышибала", 8, 5, 580, 65, 0.07, 0.18, 0.032, (0.58, 0.20, 0.92, 1), 1, False, "all", 0.07, "giant"],
    ["Палач", 8, 5, 390, 68, 0.09, 0.21, 0.027, (0.28, 0.33, 0.41, 1), 1, False, "all", 0.06, "valk"],
    ["Ледяной дракон", 8, 4, 330, 44, 0.10, 0.18, 0.027, (0.49, 0.83, 0.99, 1), 1, True, "all", 0.06, "dragon"],
    ["Гоблин с дротиками", 9, 3, 115, 38, 0.13, 0.27, 0.019, (0.09, 0.64, 0.29, 1), 1, False, "all", 0, "goblin"],
    ["Банда гоблинов", 9, 3, 80, 26, 0.13, 0.11, 0.018, (0.13, 0.77, 0.37, 1), 5, False, "all", 0, "goblin"],
    ["Гоблин-гигант", 9, 6, 860, 68, 0.08, 0.05, 0.036, (0.08, 0.50, 0.24, 1), 1, False, "buildings", 0, "giant"],
    ["Разбойники", 9, 5, 280, 44, 0.09, 0.16, 0.024, (0.05, 0.58, 0.53, 1), 3, False, "all", 0, "knight"],
    ["Бандитка", 9, 3, 290, 58, 0.13, 0.04, 0.023, (0.08, 0.72, 0.65, 1), 1, False, "all", 0, "valk"],
    ["Всадница на баране", 9, 5, 470, 68, 0.12, 0.05, 0.029, (0.71, 0.33, 0.04, 1), 1, False, "buildings", 0, "hog"],
    ["Королева лучниц", 9, 5, 340, 78, 0.09, 0.25, 0.026, (0.86, 0.15, 0.47, 1), 1, False, "all", 0, "archer"],
    ["Гоблинштейн", 9, 5, 620, 64, 0.08, 0.06, 0.032, (0.30, 0.49, 0.06, 1), 2, False, "all", 0, "giant"],
    ["Гоблин-подрывник", 9, 2, 115, 58, 0.14, 0.04, 0.019, (0.52, 0.80, 0.09, 1), 1, False, "buildings", 0.06, "goblin"],
    ["Куст-разбойник", 9, 2, 130, 34, 0.12, 0.04, 0.020, (0.08, 0.50, 0.24, 1), 2, False, "buildings", 0, "goblin"],
    ["Элитные варвары", 10, 6, 370, 88, 0.13, 0.04, 0.026, (0.98, 0.75, 0.14, 1), 2, False, "all", 0, "knight"],
    ["Огненная лучница", 10, 3, 125, 54, 0.09, 0.25, 0.021, (0.98, 0.45, 0.09, 1), 1, False, "all", 0.06, "archer"],
    ["Электрогигант", 10, 7, 1050, 68, 0.06, 0.06, 0.039, (0.05, 0.65, 0.91, 1), 1, False, "buildings", 0.07, "giant"],
    ["Электродракон", 10, 5, 310, 48, 0.09, 0.18, 0.026, (0.22, 0.74, 0.97, 1), 1, True, "all", 0.06, "dragon"],
    ["Мегарыцарь", 10, 7, 1100, 92, 0.08, 0.05, 0.038, (0.07, 0.09, 0.15, 1), 1, False, "all", 0.08, "pekka"],
    ["Рыбак", 10, 3, 310, 48, 0.09, 0.17, 0.024, (0.01, 0.52, 0.78, 1), 1, False, "all", 0, "knight"],
    ["Голем", 10, 8, 1450, 85, 0.05, 0.05, 0.042, (0.34, 0.33, 0.31, 1), 1, False, "buildings", 0, "giant"],
    ["Повозка с пушкой", 10, 5, 440, 66, 0.10, 0.22, 0.028, (0.47, 0.44, 0.42, 1), 1, False, "all", 0, "cannon"],
    ["Охотник", 10, 4, 280, 84, 0.09, 0.18, 0.024, (0.60, 0.11, 0.11, 1), 1, False, "all", 0.05, "archer"],
    ["Эликсирный голем", 10, 3, 540, 55, 0.08, 0.04, 0.030, (0.91, 0.47, 0.98, 1), 1, False, "buildings", 0, "giant"],
    ["Феникс", 10, 4, 380, 72, 0.11, 0.06, 0.028, (0.98, 0.57, 0.24, 1), 1, True, "all", 0, "dragon"],
    ["Монах", 10, 5, 650, 62, 0.09, 0.05, 0.029, (0.98, 0.80, 0.08, 1), 1, False, "all", 0, "knight"],
    ["Золотой рыцарь", 10, 4, 580, 64, 0.11, 0.05, 0.028, (0.99, 0.88, 0.28, 1), 1, False, "all", 0, "knight"],
    ["Король скелетов", 10, 4, 690, 68, 0.09, 0.05, 0.031, (0.20, 0.83, 0.60, 1), 1, False, "all", 0.07, "pekka"],
    ["Руническая гигантша", 10, 4, 680, 48, 0.08, 0.05, 0.031, (0.66, 0.33, 0.97, 1), 1, False, "buildings", 0, "giant"],
    ["Императрица духов", 10, 6, 480, 78, 0.09, 0.22, 0.029, (0.22, 0.74, 0.97, 1), 1, True, "all", 0.06, "dragon"],
    ["Грозовой рыцарь", 10, 5, 520, 68, 0.10, 0.05, 0.028, (0.01, 0.52, 0.78, 1), 1, False, "all", 0.06, "knight"],
]
for u in UNITS_DATA:
    CARDS[u[0]] = {
        "cat": "unit", "arena": u[1], "cost": u[2], "hp": u[3], "dmg": u[4],
        "spd": u[5], "rng": u[6], "r": u[7], "col": u[8], "cnt": u[9],
        "air": u[10], "tgt": u[11], "splash": u[12], "style": u[13]
    }

BUILDINGS_DATA = [
    ["Клетка с гоблином", 1, 4, 320, 0, 0, 0.031, (0.52, 0.30, 0.05, 1), 0, "Гоблины", False, False],
    ["Надгробие", 2, 3, 220, 0, 0, 0.029, (0.58, 0.64, 0.72, 1), 0, "Скелеты", False, False],
    ["Пушка", 3, 3, 340, 52, 0.23, 0.031, (0.20, 0.25, 0.33, 1), 0, None, False, False],
    ["Хижина гоблинов", 3, 5, 380, 0, 0, 0.033, (0.40, 0.64, 0.05, 1), 0, "Гоблины-копейщики", False, False],
    ["Хижина варваров", 4, 6, 520, 0, 0, 0.035, (0.71, 0.33, 0.04, 1), 0, "Варвары", False, False],
    ["Адская башня", 4, 5, 560, 95, 0.25, 0.033, (0.86, 0.15, 0.15, 1), 0, None, False, False],
    ["Башня-бомбежка", 4, 4, 460, 58, 0.23, 0.031, (0.47, 0.21, 0.06, 1), 0.07, None, False, False],
    ["Печь", 5, 4, 360, 0, 0, 0.031, (0.92, 0.35, 0.05, 1), 0, "Огненный дух", False, False],
    ["Тесла", 6, 4, 410, 62, 0.23, 0.029, (0.01, 0.52, 0.78, 1), 0, None, False, False],
    ["Мортира", 6, 4, 480, 78, 0.42, 0.032, (0.28, 0.33, 0.41, 1), 0.07, None, False, False],
    ["Арбалет", 6, 6, 540, 28, 0.43, 0.033, (0.49, 0.23, 0.93, 1), 0, None, False, False],
    ["Сборщик эликсира", 8, 6, 400, 0, 0, 0.033, (0.85, 0.27, 0.94, 1), 0, None, True, False],
    ["Гоблинский бур", 9, 4, 420, 0, 0, 0.031, (0.08, 0.50, 0.24, 1), 0, "Гоблины", False, True],
]
for b in BUILDINGS_DATA:
    CARDS[b[0]] = {
        "cat": "bld", "arena": b[1], "cost": b[2], "hp": b[3], "dmg": b[4],
        "spd": 0, "rng": b[5], "r": b[6], "col": b[7], "splash": b[8],
        "spawn": b[9], "elixir_gen": b[10], "anywhere": b[11], "cd": 0.35 if b[0] == "Арбалет" else 0.85
    }

SPELLS_DATA = [
    ["Стрелы", 1, 3, 115, 0.16, (0.97, 0.44, 0.44, 1), "damage", None],
    ["Огненный шар", 1, 4, 195, 0.12, (1.0, 0.27, 0.0, 1), "damage", None],
    ["Гоблинская бочка", 2, 3, 25, 0.07, (0.13, 0.77, 0.37, 1), "spawn", "Гоблины"],
    ["Разряд", 4, 2, 75, 0.11, (0.22, 0.74, 0.97, 1), "damage", None],
    ["Яд", 5, 4, 210, 0.16, (0.98, 0.57, 0.24, 1), "damage", None],
    ["Кладбище", 5, 5, 15, 0.14, (0.66, 0.33, 0.97, 1), "spawn", "Армия скелетов"],
    ["Бревно", 6, 2, 95, 0.13, (0.57, 0.25, 0.05, 1), "damage", None],
    ["Торнадо", 6, 3, 65, 0.18, (0.58, 0.64, 0.72, 1), "damage", None],
    ["Ракета", 6, 6, 380, 0.09, (0.86, 0.15, 0.15, 1), "damage", None],
    ["Королевская почта", 7, 3, 120, 0.13, (0.79, 0.54, 0.02, 1), "spawn", "Рыцарь"],
    ["Гигантский снежок", 8, 2, 72, 0.12, (0.88, 0.95, 1.0, 1), "freeze", None],
    ["Заморозка", 8, 4, 45, 0.14, (0.49, 0.83, 0.99, 1), "freeze", None],
    ["Молния", 8, 6, 290, 0.14, (0.05, 0.65, 0.91, 1), "damage", None],
    ["Землетрясение", 9, 3, 135, 0.15, (0.47, 0.21, 0.06, 1), "damage", None],
    ["Варварская бочка", 9, 2, 75, 0.10, (0.85, 0.47, 0.02, 1), "spawn", "Варвары"],
    ["Проклятие гоблинов", 9, 2, 65, 0.13, (0.29, 0.87, 0.50, 1), "spawn", "Гоблины"],
    ["Ярость", 10, 2, 60, 0.14, (0.91, 0.47, 0.98, 1), "rage", None],
    ["Клон", 10, 3, 40, 0.14, (0.18, 0.83, 0.75, 1), "rage", None],
    ["Зеркало", 10, 3, 125, 0.12, (0.80, 0.84, 0.88, 1), "damage", None],
    ["Бездна", 10, 3, 185, 0.12, (0.30, 0.11, 0.58, 1), "damage", None],
    ["Лоза", 10, 3, 110, 0.14, (0.09, 0.64, 0.29, 1), "freeze", None],
]
for s in SPELLS_DATA:
    CARDS[s[0]] = {
        "cat": "spell", "arena": s[1], "cost": s[2], "hp": 1, "dmg": s[3],
        "spd": 0, "rng": s[4], "r": s[4], "col": s[5], "effect": s[6], "spawn": s[7]
    }


class ArenaWidget(Widget):
    def __init__(self, battle_screen, **kwargs):
        super().__init__(**kwargs)
        self.battle_screen = battle_screen

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            nx = (touch.x - self.x) / self.width
            ny = (touch.y - self.y) / self.height
            self.battle_screen.handle_arena_tap(nx, ny)
            return True
        return super().on_touch_down(touch)


class BaseScreen(Screen):
    def on_enter(self):
        self.refresh()

    def refresh(self):
        self.clear_widgets()
        app = App.get_running_app()
        ar = app.get_arena()
        unlocked_cnt = sum(1 for c in CARDS if CARDS[c]["arena"] <= ar["id"]) + sum(1 for t in TOWERS if TOWERS[t]["arena"] <= ar["id"])

        root = BoxLayout(orientation="vertical", padding=15, spacing=12)
        top = Label(
            text=f"Трофеи: {app.data['trophies']}  |  Золото: {app.data['gold']}  |  Короны: {app.data['crowns']}",
            size_hint_y=0.08, bold=True, color=(1, 0.85, 0.2, 1)
        )
        root.add_widget(top)

        info = Label(
            text=f"[b]{ar['name']}[/b]\nОткрыто карт: {unlocked_cnt} / 125\n\nБашня: {app.data['tower']} (Ур.{app.data['tower_levels'][app.data['tower']]})\nКолода: {len(app.data['deck'])}/8 карт",
            markup=True, halign="center", size_hint_y=0.38
        )
        root.add_widget(info)

        btn_battle = Button(text="В БОЙ!", font_size="24sp", bold=True, background_color=(0.9, 0.45, 0.05, 1), size_hint_y=0.18)
        btn_battle.bind(on_release=lambda x: setattr(self.manager, "current", "battle"))
        root.add_widget(btn_battle)

        btn_deck = Button(text="КАРТЫ (125) И ПРОКАЧКА", font_size="16sp", bold=True, background_color=(0.15, 0.39, 0.92, 1), size_hint_y=0.13)
        btn_deck.bind(on_release=lambda x: setattr(self.manager, "current", "deck"))
        root.add_widget(btn_deck)

        row_utils = BoxLayout(spacing=10, size_hint_y=0.10)
        btn_tut = Button(text="Обучение", background_color=(0.2, 0.5, 0.4, 1))
        btn_tut.bind(on_release=lambda x: app.show_tutorial())
        btn_reset = Button(text="Сброс прогресса", background_color=(0.7, 0.15, 0.15, 1))
        btn_reset.bind(on_release=lambda x: app.reset_progress(self))
        row_utils.add_widget(btn_tut)
        row_utils.add_widget(btn_reset)
        root.add_widget(row_utils)

        self.add_widget(root)


class DeckScreen(Screen):
    filter_cat = "all"

    def on_enter(self):
        self.refresh()

    def set_filter(self, cat):
        self.filter_cat = cat
        self.refresh()

    def refresh(self):
        self.clear_widgets()
        app = App.get_running_app()
        max_ar = app.get_arena()["id"]

        root = BoxLayout(orientation="vertical", padding=8, spacing=6)
        header = BoxLayout(size_hint_y=0.07)
        btn_back = Button(text="< База", size_hint_x=0.25)
        btn_back.bind(on_release=lambda x: setattr(self.manager, "current", "base"))
        header.add_widget(btn_back)
        header.add_widget(Label(text=f"Золото: {app.data['gold']} | Колода: {len(app.data['deck'])}/8", bold=True))
        root.add_widget(header)

        f_bar = BoxLayout(size_hint_y=0.06, spacing=4)
        for cat_id, label in [("all", "Все"), ("unit", "Юниты (87)"), ("bld", "Здания (13)"), ("spell", "Закл. (21)"), ("tower", "Башни (4)")]:
            b = Button(text=label, font_size="11sp", background_color=(0.2, 0.5, 0.9, 1) if self.filter_cat == cat_id else (0.2, 0.22, 0.28, 1))
            b.bind(on_release=lambda x, c=cat_id: self.set_filter(c))
            f_bar.add_widget(b)
        root.add_widget(f_bar)

        scroll = ScrollView()
        grid = GridLayout(cols=2, spacing=8, size_hint_y=None, padding=4)
        grid.bind(minimum_height=grid.setter("height"))

        if self.filter_cat == "tower":
            for name, st in TOWERS.items():
                unlocked = st["arena"] <= max_ar
                is_sel = app.data["tower"] == name
                lvl = app.data["tower_levels"][name]
                cost = lvl * 100
                box = BoxLayout(orientation="vertical", size_hint_y=None, height=110, padding=4)
                if not unlocked:
                    box.add_widget(Label(text=f"{name}\n(Арена {st['arena']})", halign="center", color=(0.5, 0.5, 0.5, 1)))
                else:
                    b1 = Button(text=f"{name} (Ур.{lvl})\n{st['desc']} {'[ВЫБРАНА]' if is_sel else ''}", halign="center",
                                background_color=(0.18, 0.45, 0.75, 1) if is_sel else (0.25, 0.28, 0.35, 1))
                    b1.bind(on_release=lambda x, n=name: self.select_tower(n))
                    b2 = Button(text=f"Улучшить ({cost})", size_hint_y=0.45,
                                background_color=(0.18, 0.65, 0.35, 1) if app.data["gold"] >= cost else (0.3, 0.3, 0.3, 1))
                    b2.bind(on_release=lambda x, n=name: self.upgrade_tower(n))
                    box.add_widget(b1)
                    box.add_widget(b2)
                grid.add_widget(box)
        else:
            for name, st in CARDS.items():
                if self.filter_cat != "all" and st["cat"] != self.filter_cat:
                    continue
                unlocked = st["arena"] <= max_ar
                in_deck = name in app.data["deck"]
                lvl = app.data["levels"][name]
                cost = lvl * 100

                card_box = BoxLayout(orientation="vertical", size_hint_y=None, height=110, padding=4)
                if not unlocked:
                    card_box.add_widget(Label(text=f"{name}\n(Арена {st['arena']})", halign="center", color=(0.5, 0.5, 0.5, 1)))
                else:
                    btn_sel = Button(
                        text=f"{name} (Ур.{lvl})\n{st['cost']} эл. {'[В КОЛОДЕ]' if in_deck else ''}",
                        halign="center", font_size="12sp",
                        background_color=(0.18, 0.45, 0.75, 1) if in_deck else (0.25, 0.28, 0.35, 1)
                    )
                    btn_sel.bind(on_release=lambda x, n=name: self.toggle_card(n))
                    card_box.add_widget(btn_sel)

                    btn_up = Button(
                        text=f"Улучшить ({cost})", size_hint_y=0.42, font_size="12sp",
                        background_color=(0.18, 0.65, 0.35, 1) if app.data["gold"] >= cost else (0.3, 0.3, 0.3, 1)
                    )
                    btn_up.bind(on_release=lambda x, n=name: self.upgrade_card(n))
                    card_box.add_widget(btn_up)
                grid.add_widget(card_box)

        scroll.add_widget(grid)
        root.add_widget(scroll)
        self.add_widget(root)

    def select_tower(self, name):
        app = App.get_running_app()
        app.data["tower"] = name
        app.save_data()
        self.refresh()

    def upgrade_tower(self, name):
        app = App.get_running_app()
        cost = app.data["tower_levels"][name] * 100
        if app.data["gold"] >= cost:
            app.data["gold"] -= cost
            app.data["tower_levels"][name] += 1
            app.save_data()
            self.refresh()

    def toggle_card(self, name):
        app = App.get_running_app()
        deck = app.data["deck"]
        if name in deck and len(deck) > 4:
            deck.remove(name)
        elif name not in deck and len(deck) < 8:
            deck.append(name)
        app.save_data()
        self.refresh()

    def upgrade_card(self, name):
        app = App.get_running_app()
        cost = app.data["levels"][name] * 100
        if app.data["gold"] >= cost:
            app.data["gold"] -= cost
            app.data["levels"][name] += 1
            app.save_data()
            self.refresh()


class BattleScreen(Screen):
    def on_enter(self):
        self.clear_widgets()
        app = App.get_running_app()
        self.arena = app.get_arena()
        self.elixir = 5.0
        self.enemy_elixir = 5.0
        self.p_crowns = 0
        self.e_crowns = 0
        self.over = False
        self.time_elapsed = 0.0
        self.projectiles = []
        self.effects = []

        shuffled = app.data["deck"][:]
        random.shuffle(shuffled)
        self.hand = shuffled[:4]
        self.queue = shuffled[4:]
        self.sel = 0

        t_name = app.data["tower"]
        t_st = TOWERS[t_name]
        t_lvl = app.data["tower_levels"][t_name]

        self.units = [
            self.make_ent(0.50, 0.11, "player", {"hp": 2500, "dmg": 50, "cd": 0.7, "rng": 0.25, "r": 0.055, "col": (0.12, 0.39, 0.85, 1)}, t_lvl, True, True),
            self.make_ent(0.24, 0.23, "player", t_st, t_lvl, True, False),
            self.make_ent(0.76, 0.23, "player", t_st, t_lvl, True, False),
            self.make_ent(0.50, 0.89, "enemy", {"hp": 2500, "dmg": 50, "cd": 0.7, "rng": 0.25, "r": 0.055, "col": (0.85, 0.16, 0.16, 1)}, 1, True, True),
            self.make_ent(0.24, 0.77, "enemy", TOWERS["Принцесса"], 1, True, False),
            self.make_ent(0.76, 0.77, "enemy", TOWERS["Принцесса"], 1, True, False),
        ]

        layout = BoxLayout(orientation="vertical")
        self.top_lbl = Label(text="Короны: Вы 0 : 0 Враг", size_hint_y=0.06, bold=True)
        layout.add_widget(self.top_lbl)

        self.arena_widget = ArenaWidget(self, size_hint_y=0.74)
        layout.add_widget(self.arena_widget)

        self.elixir_lbl = Label(text="Эликсир: 5 / 10", size_hint_y=0.05, bold=True, color=(0.9, 0.4, 0.95, 1))
        layout.add_widget(self.elixir_lbl)

        self.hand_box = BoxLayout(size_hint_y=0.15, spacing=4, padding=4)
        layout.add_widget(self.hand_box)
        self.add_widget(layout)

        self.render_hand()
        self.event = Clock.schedule_interval(self.update, 1 / 30.0)

    def on_leave(self):
        if hasattr(self, "event"):
            self.event.cancel()

    def make_ent(self, x, y, team, st, lvl=1, is_tower=False, is_king=False, is_bld=False):
        m = 1 + (lvl - 1) * 0.1
        hp = int(st.get("hp", 100) * m)
        return {
            "x": x, "y": y, "team": team, "max_hp": hp, "hp": hp,
            "dmg": int(st.get("dmg", 0) * m), "spd": st.get("spd", 0),
            "rng": st.get("rng", 0), "r": st.get("r", 0.025),
            "col": st.get("col", st.get("color", (1, 1, 1, 1))),
            "tgt": st.get("tgt", "all"), "splash": st.get("splash", 0),
            "air": st.get("air", False), "max_cd": st.get("cd", 0.8),
            "cd": 0.0, "is_tower": is_tower, "is_king": is_king, "is_bld": is_bld,
            "style": st.get("style", "knight"), "spawn": st.get("spawn"),
            "elixir_gen": st.get("elixir_gen", False), "sup_cd": 3.5, "freeze": 0.0, "rage": 0.0
        }

    def render_hand(self):
        self.hand_box.clear_widgets()
        for i, name in enumerate(self.hand):
            st = CARDS[name]
            btn = Button(
                text=f"{name}\n{st['cost']} эл.", halign="center", font_size="11sp",
                background_color=(0.2, 0.7, 0.3, 1) if self.sel == i else (0.25, 0.27, 0.32, 1)
            )
            btn.bind(on_release=lambda x, idx=i: self.select_slot(idx))
            self.hand_box.add_widget(btn)

    def select_slot(self, idx):
        self.sel = idx
        self.render_hand()

    def handle_arena_tap(self, nx, ny):
        if self.over:
            return
        name = self.hand[self.sel]
        st = CARDS[name]
        anywhere = st["cat"] == "spell" or st.get("anywhere", False)
        if (anywhere or ny < 0.47) and self.elixir >= st["cost"]:
            self.elixir -= st["cost"]
            self.spawn_card(name, nx, ny, "player")
            used = self.hand.pop(self.sel)
            self.queue.append(used)
            self.hand.insert(self.sel, self.queue.pop(0))
            self.render_hand()

    def spawn_card(self, name, nx, ny, team):
        st = CARDS[name]
        app = App.get_running_app()
        lvl = app.data["levels"][name] if team == "player" else 1

        if st["cat"] == "spell":
            dmg = int(st["dmg"] * (1 + (lvl - 1) * 0.1))
            eff = st.get("effect", "damage")
            self.effects.append({"x": nx, "y": ny, "r": st["r"], "col": st["col"], "t": 0.45})
            for u in self.units:
                if u["team"] != team and math.hypot(u["x"] - nx, u["y"] - ny) <= st["r"] + u["r"]:
                    u["hp"] -= dmg
                    if eff == "freeze":
                        u["freeze"] = 3.0
                if u["team"] == team and eff == "rage" and math.hypot(u["x"] - nx, u["y"] - ny) <= st["r"] + u["r"]:
                    u["rage"] = 5.0
            if eff == "spawn" and st.get("spawn") in CARDS:
                sp = CARDS[st["spawn"]]
                for i in range(sp.get("cnt", 1)):
                    self.units.append(self.make_ent(nx + (i - 1) * 0.025, ny, team, sp, lvl))
            return
        if st["cat"] == "bld":
            self.units.append(self.make_ent(nx, ny, team, st, lvl, False, False, True))
            return

        for i in range(st.get("cnt", 1)):
            ox = ((i % 3) - 1) * 0.028
            oy = (i // 3) * 0.02
            self.units.append(self.make_ent(nx + ox, ny + oy, team, st, lvl))

    def update(self, dt):
        if self.over:
            return

        self.time_elapsed += dt
        self.elixir = min(10.0, self.elixir + dt * 0.75)
        self.enemy_elixir = min(10.0, self.enemy_elixir + dt * 0.75)
        self.elixir_lbl.text = f"Эликсир: {int(self.elixir)} / 10"
        self.top_lbl.text = f"Короны: Вы {self.p_crowns} : {self.e_crowns} Враг"

        if self.enemy_elixir >= 4 and random.random() < 0.028:
            avail = [k for k, v in CARDS.items() if v["arena"] <= self.arena["id"]]
            pick = random.choice(avail)
            if self.enemy_elixir >= CARDS[pick]["cost"]:
                self.enemy_elixir -= CARDS[pick]["cost"]
                self.spawn_card(pick, random.choice([0.24, 0.76]), 0.68, "enemy")

        for u in self.units:
            if u["hp"] <= 0:
                continue
            if u["is_bld"]:
                u["hp"] -= u["max_hp"] * dt * 0.03
                if u["hp"] <= 0:
                    continue
            if u["freeze"] > 0:
                u["freeze"] -= dt
                continue
            sp_mult = 1.35 if u["rage"] > 0 else 1.0
            if u["rage"] > 0:
                u["rage"] -= dt
            if u["cd"] > 0:
                u["cd"] -= dt

            if u["spawn"] or u["elixir_gen"]:
                u["sup_cd"] -= dt
                if u["sup_cd"] <= 0:
                    if u["spawn"] and u["spawn"] in CARDS:
                        self.units.append(self.make_ent(u["x"], u["y"] + (0.04 if u["team"] == "player" else -0.04), u["team"], CARDS[u["spawn"]]))
                    if u["elixir_gen"]:
                        if u["team"] == "player":
                            self.elixir = min(10.0, self.elixir + 1.0)
                        else:
                            self.enemy_elixir = min(10.0, self.enemy_elixir + 1.0)
                    u["sup_cd"] = 4.2

            if u["dmg"] <= 0:
                continue

            enemies = [e for e in self.units if e["hp"] > 0 and e["team"] != u["team"] and (u["tgt"] != "buildings" or e["is_tower"] or e["is_bld"])]
            if not enemies:
                continue

            tgt = min(enemies, key=lambda e: math.hypot(u["x"] - e["x"], u["y"] - e["y"]))
            dist = math.hypot(u["x"] - tgt["x"], u["y"] - tgt["y"])

            if dist <= u["rng"] + u["r"] + tgt["r"]:
                if u["cd"] <= 0:
                    if u["splash"] > 0:
                        for e in enemies:
                            if math.hypot(e["x"] - tgt["x"], e["y"] - tgt["y"]) <= u["splash"] + e["r"]:
                                e["hp"] -= u["dmg"]
                    else:
                        tgt["hp"] -= u["dmg"]
                    if u["rng"] > 0.12:
                        self.projectiles.append({"x1": u["x"], "y1": u["y"], "x2": tgt["x"], "y2": tgt["y"], "col": u["col"], "t": 0.18})
                    u["cd"] = u["max_cd"] / sp_mult
            elif not u["is_tower"] and not u["is_bld"]:
                dx, dy = tgt["x"], tgt["y"]
                if not u["air"] and ((u["y"] < 0.47 and tgt["y"] > 0.53) or (u["y"] > 0.53 and tgt["y"] < 0.47)):
                    bx = 0.24 if abs(u["x"] - 0.24) < abs(u["x"] - 0.76) else 0.76
                    if abs(u["x"] - bx) > 0.03:
                        dx, dy = bx, 0.50
                ang = math.atan2(dy - u["y"], dx - u["x"])
                u["x"] += math.cos(ang) * u["spd"] * dt * sp_mult
                u["y"] += math.sin(ang) * u["spd"] * dt * sp_mult

        for u in self.units:
            if u["is_tower"] and u["hp"] <= 0:
                if u["team"] == "enemy":
                    self.p_crowns = 3 if u["is_king"] else min(3, self.p_crowns + 1)
                else:
                    self.e_crowns = 3 if u["is_king"] else min(3, self.e_crowns + 1)

        self.units = [u for u in self.units if u["hp"] > 0]
        self.projectiles = [p for p in self.projectiles if (p.update({"t": p["t"] - dt}) or p["t"] > 0)]
        self.effects = [ef for ef in self.effects if (ef.update({"t": ef["t"] - dt}) or ef["t"] > 0)]

        p_king = any(u["team"] == "player" and u["is_king"] for u in self.units)
        e_king = any(u["team"] == "enemy" and u["is_king"] for u in self.units)

        if not p_king or not e_king:
            self.over = True
            won = not e_king
            app = App.get_running_app()
            t_delta = 30 if won else -15
            gold_gain = 100 if won else 25
            app.data["trophies"] = max(0, app.data["trophies"] + t_delta)
            app.data["gold"] += gold_gain
            app.data["crowns"] += self.p_crowns
            app.save_data()

            box = BoxLayout(orientation="vertical", padding=15, spacing=10)
            box.add_widget(Label(text=f"{'ПОБЕДА!' if won else 'ПОРАЖЕНИЕ!'}\nКороны: {self.p_crowns} : {self.e_crowns}\nТрофеи: {t_delta:+d} | Золото: +{gold_gain}", halign="center"))
            btn = Button(text="На Базу", size_hint_y=0.4)
            pop = Popup(title="Итоги боя", content=box, size_hint=(0.8, 0.45), auto_dismiss=False)
            btn.bind(on_release=lambda x: (pop.dismiss(), setattr(self.manager, "current", "base")))
            box.add_widget(btn)
            pop.open()
            return

        self.draw_arena()

    def draw_tower_texture(self, cx, cy, rad, is_king, is_player):
        Color(0.08, 0.12, 0.06, 0.45)
        RoundedRectangle(pos=(cx - rad * 1.12, cy - rad * 1.15), size=(rad * 2.24, rad * 2.15), radius=[8])
        Color(0.45, 0.47, 0.52, 1)
        RoundedRectangle(pos=(cx - rad * 1.05, cy - rad * 1.05), size=(rad * 2.1, rad * 2.1), radius=[6])
        Color(0.72, 0.74, 0.78, 1)
        RoundedRectangle(pos=(cx - rad * 0.92, cy - rad * 0.90), size=(rad * 1.84, rad * 1.84), radius=[5])

        roof_col = (0.14, 0.42, 0.88, 1) if is_player else (0.85, 0.18, 0.18, 1)
        roof_light = (0.28, 0.58, 0.98, 1) if is_player else (0.96, 0.34, 0.34, 1)
        Color(*roof_col)
        RoundedRectangle(pos=(cx - rad * 0.80, cy - rad * 0.78), size=(rad * 1.60, rad * 1.60), radius=[4])
        Color(*roof_light)
        RoundedRectangle(pos=(cx - rad * 0.65, cy - rad * 0.60), size=(rad * 1.30, rad * 1.25), radius=[3])

        Color(0.84, 0.86, 0.90, 1)
        b_sz = rad * 0.36
        for dx in (-rad * 0.92, rad * 0.56):
            for dy in (-rad * 0.90, rad * 0.58):
                Rectangle(pos=(cx + dx, cy + dy), size=(b_sz, b_sz))

        if is_king:
            Color(1.0, 0.82, 0.12, 1)
            cw, ch = rad * 0.75, rad * 0.45
            Rectangle(pos=(cx - cw / 2, cy - ch / 2), size=(cw, ch * 0.5))
            Triangle(points=[cx - cw / 2, cy, cx - cw / 4, cy + ch * 0.6, cx, cy])
            Triangle(points=[cx - cw / 6, cy, cx, cy + ch * 0.75, cx + cw / 6, cy])
            Triangle(points=[cx, cy, cx + cw / 4, cy + ch * 0.6, cx + cw / 2, cy])
        else:
            Color(0.95, 0.85, 0.35, 1)
            Ellipse(pos=(cx - rad * 0.25, cy - rad * 0.25), size=(rad * 0.5, rad * 0.5))

    def draw_unit_texture(self, cx, cy, rad, u, bob):
        is_player = u["team"] == "player"
        team_col = (0.15, 0.48, 0.95, 1) if is_player else (0.90, 0.20, 0.20, 1)
        style = u["style"]

        shadow_offset = rad * 1.1 if u["air"] else rad * 0.25
        Color(0.05, 0.08, 0.04, 0.42)
        Ellipse(pos=(cx - rad * 0.85, cy - rad * 0.6 - shadow_offset), size=(rad * 1.7, rad * 0.9))

        Color(*team_col)
        Ellipse(pos=(cx - rad * 1.05, cy - rad * 0.85), size=(rad * 2.1, rad * 1.7))

        y_draw = cy + bob

        if u["is_bld"]:
            Color(*u["col"])
            RoundedRectangle(pos=(cx - rad, y_draw - rad * 0.85), size=(rad * 2, rad * 1.7), radius=[5])
            Color(0.18, 0.20, 0.24, 1)
            Rectangle(pos=(cx - rad * 0.35, y_draw - rad * 0.2), size=(rad * 0.7, rad * 1.2))
            return

        if style == "knight":
            Color(*team_col)
            Ellipse(pos=(cx - rad * 0.85, y_draw - rad * 0.7), size=(rad * 1.7, rad * 1.5))
            Color(0.78, 0.82, 0.88, 1)
            Ellipse(pos=(cx - rad * 0.6, y_draw - rad * 0.4), size=(rad * 1.2, rad * 1.1))
            Color(0.65, 0.42, 0.20, 1)
            Rectangle(pos=(cx - rad * 0.55, y_draw - rad * 0.05), size=(rad * 1.1, rad * 0.22))
            Color(0.90, 0.94, 0.98, 1)
            Rectangle(pos=(cx + rad * 0.75, y_draw - rad * 0.1), size=(rad * 0.24, rad * 1.15))
        elif style == "archer":
            Color(0.18, 0.62, 0.32, 1)
            Ellipse(pos=(cx - rad * 0.8, y_draw - rad * 0.7), size=(rad * 1.6, rad * 1.4))
            Color(*u["col"])
            Ellipse(pos=(cx - rad * 0.55, y_draw - rad * 0.35), size=(rad * 1.1, rad * 1.05))
            Color(0.55, 0.32, 0.12, 1)
            Line(circle=(cx + rad * 0.5, y_draw + rad * 0.1, rad * 0.7, -60, 60), width=1.8)
        elif style == "giant":
            Color(*u["col"])
            Ellipse(pos=(cx - rad * 0.95, y_draw - rad * 0.8), size=(rad * 1.9, rad * 1.7))
            Color(0.42, 0.24, 0.10, 1)
            RoundedRectangle(pos=(cx - rad * 0.75, y_draw - rad * 0.65), size=(rad * 1.5, rad * 1.2), radius=[4])
            Color(0.85, 0.35, 0.10, 1)
            Ellipse(pos=(cx - rad * 0.45, y_draw + rad * 0.05), size=(rad * 0.9, rad * 0.75))
        elif style == "pekka":
            Color(*u["col"])
            RoundedRectangle(pos=(cx - rad * 0.9, y_draw - rad * 0.8), size=(rad * 1.8, rad * 1.65), radius=[6])
            Color(0.85, 0.25, 0.65, 1) if not is_player else Color(0.20, 0.75, 0.98, 1)
            Triangle(points=[cx + rad * 0.8, y_draw + rad * 0.4, cx + rad * 1.15, y_draw + rad * 1.1, cx + rad * 0.4, y_draw + rad * 0.7])
            Rectangle(pos=(cx - rad * 0.45, y_draw + rad * 0.15), size=(rad * 0.9, rad * 0.22))
        elif style == "dragon":
            Color(*u["col"])
            wing_flap = math.sin(self.time_elapsed * 18) * rad * 0.35
            Triangle(points=[cx - rad * 0.5, y_draw, cx - rad * 1.5, y_draw + wing_flap, cx - rad * 0.4, y_draw + rad * 0.5])
            Triangle(points=[cx + rad * 0.5, y_draw, cx + rad * 1.5, y_draw + wing_flap, cx + rad * 0.4, y_draw + rad * 0.5])
            Ellipse(pos=(cx - rad * 0.8, y_draw - rad * 0.7), size=(rad * 1.6, rad * 1.5))
        elif style == "minion":
            Color(*u["col"])
            Ellipse(pos=(cx - rad * 0.75, y_draw - rad * 0.7), size=(rad * 1.5, rad * 1.4))
            Color(0.75, 0.85, 1.0, 0.8)
            Triangle(points=[cx - rad * 0.4, y_draw, cx - rad * 1.35, y_draw + rad * 0.4, cx - rad * 0.3, y_draw + rad * 0.4])
            Triangle(points=[cx + rad * 0.4, y_draw, cx + rad * 1.35, y_draw + rad * 0.4, cx + rad * 0.3, y_draw + rad * 0.4])
        elif style == "valk":
            Color(*u["col"])
            Ellipse(pos=(cx - rad * 0.8, y_draw - rad * 0.7), size=(rad * 1.6, rad * 1.5))
            Color(0.75, 0.80, 0.86, 1)
            Line(circle=(cx, y_draw, rad * 1.15), width=1.6)
        else:
            Color(*u["col"])
            Ellipse(pos=(cx - rad * 0.8, y_draw - rad * 0.7), size=(rad * 1.6, rad * 1.5))
            Color(0.15, 0.15, 0.15, 1)
            Ellipse(pos=(cx - rad * 0.35, y_draw + rad * 0.1), size=(rad * 0.22, rad * 0.22))
            Ellipse(pos=(cx + rad * 0.13, y_draw + rad * 0.1), size=(rad * 0.22, rad * 0.22))

    def draw_arena(self):
        aw = self.arena_widget
        aw.canvas.clear()
        with aw.canvas:
            cols, rows = 10, 16
            cw, ch = aw.width / cols, aw.height / rows
            for r in range(rows):
                for c in range(cols):
                    Color(*(self.arena["c1"] if (r + c) % 2 == 0 else self.arena["c2"]))
                    Rectangle(pos=(aw.x + c * cw, aw.y + r * ch), size=(cw + 0.5, ch + 0.5))

            Color(*self.arena["path"])
            path_w = aw.width * 0.075
            for lx in (0.24, 0.76):
                Rectangle(pos=(aw.x + aw.width * lx - path_w / 2, aw.y + aw.height * 0.12), size=(path_w, aw.height * 0.76))
            Rectangle(pos=(aw.x + aw.width * 0.24, aw.y + aw.height * 0.11 - path_w / 2), size=(aw.width * 0.52, path_w))
            Rectangle(pos=(aw.x + aw.width * 0.24, aw.y + aw.height * 0.89 - path_w / 2), size=(aw.width * 0.52, path_w))

            ry, rh = aw.y + aw.height * 0.47, aw.height * 0.06
            Color(0.32, 0.25, 0.16, 1)
            Rectangle(pos=(aw.x, ry - 3), size=(aw.width, rh + 6))
            Color(0.16, 0.58, 0.88, 1)
            Rectangle(pos=(aw.x, ry), size=(aw.width, rh))
            Color(0.45, 0.80, 0.98, 0.7)
            wave_shift = (self.time_elapsed * 25) % 40
            for wx in range(-40, int(aw.width) + 40, 40):
                Rectangle(pos=(aw.x + wx + wave_shift, ry + rh * 0.35), size=(18, 2.5))
                Rectangle(pos=(aw.x + wx - wave_shift + 20, ry + rh * 0.68), size=(14, 2.0))

            for bx in (0.24, 0.76):
                mx = aw.x + aw.width * (bx - 0.055)
                my = aw.y + aw.height * 0.455
                mw, mh = aw.width * 0.11, aw.height * 0.09
                Color(0.08, 0.22, 0.35, 0.5)
                Rectangle(pos=(mx - 2, my - 3), size=(mw + 4, mh + 4))
                Color(0.65, 0.42, 0.20, 1)
                Rectangle(pos=(mx, my), size=(mw, mh))
                Color(0.45, 0.26, 0.10, 1)
                for p in range(5):
                    Rectangle(pos=(mx, my + (mh / 5.0) * p), size=(mw, 1.5))
                Color(0.38, 0.20, 0.08, 1)
                Rectangle(pos=(mx - 2, my), size=(3, mh))
                Rectangle(pos=(mx + mw - 1, my), size=(3, mh))

            sorted_units = sorted(self.units, key=lambda item: 1 if item["air"] else 0)
            for idx, u in enumerate(sorted_units):
                cx = aw.x + u["x"] * aw.width
                cy = aw.y + u["y"] * aw.height
                rad = u["r"] * aw.width

                if u["is_tower"]:
                    self.draw_tower_texture(cx, cy, rad, u["is_king"], u["team"] == "player")
                else:
                    bob = math.sin(self.time_elapsed * 12 + idx) * 2.2 if u["spd"] > 0 else 0
                    self.draw_unit_texture(cx, cy, rad, u, bob)

                bw, bh = rad * 2.1, 5
                hx, hy = cx - bw / 2, cy + rad + 5
                Color(0, 0, 0, 0.7)
                Rectangle(pos=(hx - 1, hy - 1), size=(bw + 2, bh + 2))
                Color(*(0.18, 0.58, 1.0, 1) if u["team"] == "player" else (0.95, 0.22, 0.22, 1))
                Rectangle(pos=(hx, hy), size=(bw * max(0, u["hp"] / u["max_hp"]), bh))

            for p in self.projectiles:
                Color(*p["col"])
                Line(points=[aw.x + p["x1"] * aw.width, aw.y + p["y1"] * aw.height, aw.x + p["x2"] * aw.width, aw.y + p["y2"] * aw.height], width=2.5)
            for ef in self.effects:
                Color(ef["col"][0], ef["col"][1], ef["col"][2], 0.35)
                er = ef["r"] * aw.width
                Ellipse(pos=(aw.x + ef["x"] * aw.width - er, aw.y + ef["y"] * aw.height - er), size=(er * 2, er * 2))


class ClashRoyaleMobileApp(App):
    def build(self):
        self.save_path = os.path.join(self.user_data_dir, "cr_save_125.json")
        self.load_data()
        sm = ScreenManager()
        sm.add_widget(BaseScreen(name="base"))
        sm.add_widget(DeckScreen(name="deck"))
        sm.add_widget(BattleScreen(name="battle"))
        if not self.data.get("tut_done"):
            Clock.schedule_once(lambda dt: self.show_tutorial(), 0.5)
        return sm

    def get_arena(self):
        curr = ARENAS[0]
        for a in ARENAS:
            if self.data["trophies"] >= a["trophies"]:
                curr = a
        return curr

    def load_data(self):
        self.data = {
            "gold": 400, "trophies": 0, "crowns": 0, "tut_done": False,
            "tower": "Принцесса",
            "deck": ["Рыцарь", "Лучницы", "Гигант", "Мини-П.Е.К.К.А", "Мушкетер", "Стрелы", "Огненный шар"],
            "levels": {k: 1 for k in CARDS},
            "tower_levels": {k: 1 for k in TOWERS}
        }
        if os.path.exists(self.save_path):
            try:
                with open(self.save_path, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                    self.data.update(saved)
                    for k in CARDS:
                        self.data["levels"].setdefault(k, 1)
                    for k in TOWERS:
                        self.data["tower_levels"].setdefault(k, 1)
            except Exception:
                pass

    def save_data(self):
        try:
            with open(self.save_path, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False)
        except Exception:
            pass

    def show_tutorial(self):
        box = BoxLayout(orientation="vertical", padding=15, spacing=10)
        box.add_widget(Label(text="1. Собирайте и улучшайте колоду из 125 карт.\n2. Нажмите «В БОЙ!» на главной базе.\n3. Тапайте по карте снизу и по своей\nполовине поля, чтобы высадить войска!", halign="center"))
        btn = Button(text="Понятно!", size_hint_y=0.35)
        pop = Popup(title="Обучение", content=box, size_hint=(0.85, 0.45))
        btn.bind(on_release=lambda x: (setattr(self, "data", {**self.data, "tut_done": True}), self.save_data(), pop.dismiss()))
        box.add_widget(btn)
        pop.open()

    def reset_progress(self, base_screen):
        if os.path.exists(self.save_path):
            os.remove(self.save_path)
        self.load_data()
        base_screen.refresh()


if __name__ == "__main__":
    ClashRoyaleMobileApp().run()
