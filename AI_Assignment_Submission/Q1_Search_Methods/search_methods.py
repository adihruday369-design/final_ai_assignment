
import random, math

class Board:
    def __init__(self):
        self.cells=[' ']*9

    def moves(self):
        return [i for i,v in enumerate(self.cells) if v==' ']

    def play(self,pos,p):
        self.cells[pos]=p

    def undo(self,pos):
        self.cells[pos]=' '

    def result(self):
        wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in wins:
            if self.cells[a]==self.cells[b]==self.cells[c] != ' ':
                return self.cells[a]
        if ' ' not in self.cells:
            return 'D'
        return None

def minimax(g,maxing):
    r=g.result()
    if r=='X': return 1
    if r=='O': return -1
    if r=='D': return 0
    scores=[]
    for m in g.moves():
        g.play(m,'X' if maxing else 'O')
        scores.append(minimax(g,not maxing))
        g.undo(m)
    return max(scores) if maxing else min(scores)

def alpha_beta(g,a,b,maxing):
    r=g.result()
    if r=='X': return 1
    if r=='O': return -1
    if r=='D': return 0
    if maxing:
        v=-999
        for m in g.moves():
            g.play(m,'X')
            v=max(v,alpha_beta(g,a,b,False))
            g.undo(m)
            a=max(a,v)
            if a>=b: break
        return v
    v=999
    for m in g.moves():
        g.play(m,'O')
        v=min(v,alpha_beta(g,a,b,True))
        g.undo(m)
        b=min(b,v)
        if a>=b: break
    return v

print("Search Algorithms Demo")
