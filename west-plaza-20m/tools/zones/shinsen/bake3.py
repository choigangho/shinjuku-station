"""세 층의 빛을 한 번에 계산한다(계단으로 새는 빛 때문에). 공용 bake.py를 그대로 쓰되, 주변 그림을 볼 자리만 층마다 넣는다"""
import os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../bake.py');s=open(T).read();a="([D['zone']['env']] if 'zone' in D else";assert a in s;__file__=T
exec(compile(s.replace(a,"(D['envs'] if 'envs' in D else"),T,'exec'))
