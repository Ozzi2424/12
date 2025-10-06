import tkinter as tk
import random

SIZE, CELL = 10, 36
W, H = SIZE*CELL, SIZE*CELL

root = tk.Tk(); root.title('Морской бой')
cv = tk.Canvas(root, width=W, height=H, bg='#0b1220', highlightthickness=0)
cv.pack()

def grid():
    for i in range(SIZE+1):
        x=i*CELL; cv.create_line(x,0,x,H,fill='#1f2937'); cv.create_line(0,x,W,x,fill='#1f2937')

def idx(rc):
    r,c=rc; return r*SIZE+c

ships = set(random.sample(range(SIZE*SIZE), 15))
shots = set()

def draw_cell(r,c,hit):
    x0,y0=c*CELL+2,r*CELL+2; x1,y1=x0+CELL-4,y0+CELL-4
    fill = ('#ef4444' if hit else '#3b82f6')
    cv.create_rectangle(x0,y0,x1,y1, outline='#111827', width=2, fill=fill)

def click(e):
    if len(ships-shots)==0: return
    c=e.x//CELL; r=e.y//CELL
    if not (0<=r<SIZE and 0<=c<SIZE): return
    k=idx((r,c))
    if k in shots: return
    shots.add(k)
    hit = k in ships
    draw_cell(r,c,hit)
    if len(ships-shots)==0:
        cv.create_text(W//2,H//2, text='Победа!', fill='#22c55e', font=('Segoe UI',32,'bold'))

grid()
cv.bind('<Button-1>', click)
root.mainloop()

