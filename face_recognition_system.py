
"""
Face Recognition System
-----------------------
Author: Your Name
Description:
    Compares a randomly generated human face to a CSV-based database
    and finds the closest match using ratio-based facial feature comparison.
    Optional turtle-based visualization is available.

Features:
    - Ratio-based matching using head, eye, and nose proportions
    - CSV-based database with auto-generation if missing
    - Optional visualization of compared faces
    - Clean text-based menu

Usage:
    python face_recognition_system.py
"""

import os
import random
import math
import turtle

# ============================================================
# FILE I/O
# ============================================================

def read_csv(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    labels = lines[0].strip()
    data = [line.strip().split(",") for line in lines[1:]]
    cast(data)
    return labels, data

def cast(nested):
    for i in range(len(nested)):
        for j in range(len(nested[i])):
            nested[i][j] = int(nested[i][j])

# ============================================================
# DATA MAKER
# ============================================================

def make_random_face():
    face = [0] * 8
    face[0] = random.randrange(100, 200)  # head height
    face[1] = random.randrange(100, 200)  # head width
    face[2] = random.randrange(7, 25)     # eye delta
    face[3] = random.randrange(15, 30)    # eye length
    face[4] = random.randrange(20, 45)    # nose length
    face[5] = random.randrange(5, 15)     # nose width
    face[6] = random.randrange(3, 15)     # mouth delta
    face[7] = random.randrange(20, 50)    # mouth length
    return face

def make_faces_datafile(filename, count):
    with open(filename, "w") as f:
        f.write(
            "Head Height,Head Width,Eye Delta,Eye Length,"
            "Nose Length,Nose Width,Mouth Delta,Mouth Length\n"
        )
        for _ in range(count):
            face = make_random_face()
            f.write(",".join(map(str, face)) + "\n")

# ============================================================
# VISUALIZATION (optional)
# ============================================================

def draw_face(t, face, x, y):
    HEAD_HEIGHT, HEAD_WIDTH, EYE_DELTA, EYE_LENGTH,         NOSE_LENGTH, NOSE_WIDTH, MOUTH_DELTA, MOUTH_LENGTH = range(8)

    def draw_head():
        w_radius = face[HEAD_WIDTH] // 2
        h_radius = face[HEAD_HEIGHT] // 2
        t.up()
        t.goto(x, y)
        t.seth(90)
        t.fd((w_radius - h_radius) / math.sqrt(2))
        t.left(135)
        t.fd(w_radius)
        t.seth(-45)
        t.down()
        for r in (w_radius, h_radius) * 2:
            t.circle(r, 90)

    def draw_eyes():
        t.setheading(0)
        t.pensize(5)
        t.pencolor("brown")
        t.penup()
        t.goto(face[EYE_DELTA] + x, y)
        t.pendown()
        t.forward(face[EYE_LENGTH])
        t.penup()
        t.goto(-face[EYE_DELTA] + x, y)
        t.pendown()
        t.setheading(180)
        t.forward(face[EYE_LENGTH])
        t.pencolor("black")
        t.pensize(1)

    def draw_nose():
        hyp = math.sqrt(face[NOSE_LENGTH] ** 2 + face[NOSE_WIDTH] ** 2)
        eye_angle = math.degrees(math.asin(face[NOSE_WIDTH] / hyp))
        t.up()
        t.goto(x, y + 2)
        t.down()
        t.setheading(-90 - eye_angle)
        t.forward(hyp)
        t.setheading(0)
        t.forward(face[NOSE_WIDTH])

    def draw_mouth():
        t.up()
        t.goto(-face[MOUTH_LENGTH] // 2 + x, -face[NOSE_LENGTH] - face[MOUTH_DELTA] + y)
        t.down()
        t.forward(face[MOUTH_LENGTH])

    t.hideturtle()
    t.speed(10)
    draw_head()
    draw_eyes()
    draw_nose()
    draw_mouth()

# ============================================================
# FACE RECOGNITION LOGIC
# ============================================================

def sum_error_faces(f1, f2):
    head_ratio1, head_ratio2 = f1[0] / f1[1], f2[0] / f2[1]
    eye_ratio1 = ((f1[2] - f1[3]) / 2) / f1[3]
    eye_ratio2 = ((f2[2] - f2[3]) / 2) / f2[3]
    nose_ratio1, nose_ratio2 = f1[4] / f1[0], f2[4] / f2[0]
    return (head_ratio1 - head_ratio2) ** 2 +            (eye_ratio1 - eye_ratio2) ** 2 +            (nose_ratio1 - nose_ratio2) ** 2

def find_best_match_face(face, db):
    min_val = float("inf")
    min_index = None
    for i, candidate in enumerate(db):
        score = sum_error_faces(face, candidate)
        if score < min_val:
            min_val = score
            min_index = i
    return min_index, min_val

# ============================================================
# MAIN PROGRAM
# ============================================================

FACE_DB = "face_database.csv"

def ensure_database():
    if not os.path.exists(FACE_DB):
        make_faces_datafile(FACE_DB, 1000)

def face_recognition():
    _, faces_db = read_csv(FACE_DB)
    face = make_random_face()
    idx, score = find_best_match_face(face, faces_db)
    print(f"Random face: {face}")
    print(f"Best match in DB: {faces_db[idx]} (Score: {score})")
    show = input("Visualize faces with turtle? (y/n): ").lower()
    if show == "y":
        t = turtle.Turtle()
        draw_face(t, face, -150, 0)
        draw_face(t, faces_db[idx], 150, 0)
        turtle.done()

def main_menu():
    ensure_database()
    while True:
        print("\n--- Face Recognition System ---")
        print("1. Face Recognition")
        print("2. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            face_recognition()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main_menu()
