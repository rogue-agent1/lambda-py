#!/usr/bin/env python3
"""Lambda calculus interpreter."""
import re,argparse
class Var:
    def __init__(self,name): self.name=name
    def __repr__(self): return self.name
class Abs:
    def __init__(self,param,body): self.param=param; self.body=body
    def __repr__(self): return f"(λ{self.param}.{self.body})"
class App:
    def __init__(self,func,arg): self.func=func; self.arg=arg
    def __repr__(self): return f"({self.func} {self.arg})"
def substitute(expr,var,val):
    if isinstance(expr,Var): return val if expr.name==var else expr
    if isinstance(expr,Abs):
        if expr.param==var: return expr
        return Abs(expr.param,substitute(expr.body,var,val))
    if isinstance(expr,App): return App(substitute(expr.func,var,val),substitute(expr.arg,var,val))
def beta_reduce(expr,max_steps=100):
    for _ in range(max_steps):
        r=step(expr)
        if r is None: return expr
        expr=r
    return expr
def step(expr):
    if isinstance(expr,App):
        if isinstance(expr.func,Abs): return substitute(expr.func.body,expr.func.param,expr.arg)
        r=step(expr.func)
        if r: return App(r,expr.arg)
        r=step(expr.arg)
        if r: return App(expr.func,r)
    if isinstance(expr,Abs):
        r=step(expr.body)
        if r: return Abs(expr.param,r)
    return None
def parse(s):
    s=s.strip()
    if s.startswith("(") and s.endswith(")"): s=s[1:-1]
    if s.startswith("λ") or s.startswith("\\"):
        s=s[1:]; dot=s.index("."); return Abs(s[:dot].strip(),parse(s[dot+1:]))
    parts=s.split(None,1)
    if len(parts)==1: return Var(parts[0])
    return App(parse(parts[0]),parse(parts[1]))
def main():
    p=argparse.ArgumentParser(); p.add_argument("expr"); p.add_argument("--steps",type=int,default=100)
    a=p.parse_args()
    expr=parse(a.expr); print(f"Input: {expr}")
    result=beta_reduce(expr,a.steps); print(f"Result: {result}")
if __name__=="__main__": main()
